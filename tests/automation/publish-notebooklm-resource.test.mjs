import assert from 'node:assert/strict'
import { execFile } from 'node:child_process'
import { mkdir, mkdtemp, rm, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { test } from 'node:test'
import { fileURLToPath } from 'node:url'
import { promisify } from 'node:util'

const execFileAsync = promisify(execFile)
const HERE = path.dirname(fileURLToPath(import.meta.url))
const PUBLISH_SH = path.resolve(HERE, '../../automation/publish-notebooklm-resource.sh')

async function git(cwd, ...args) {
  const { stdout } = await execFileAsync('git', ['-C', cwd, ...args])
  return stdout.trim()
}

test('publish-notebooklm-resource delivers via clean worktree without touching staged foreign edits', async () => {
  const root = await mkdtemp(path.join(tmpdir(), 'lag-publish-dirty-idx-'))
  try {
    const bare = path.join(root, 'origin.git')
    const local = path.join(root, 'AI-Life-Mentor')
    await mkdir(bare, { recursive: true })
    await execFileAsync('git', ['init', '--bare', '-b', 'main', bare])
    await execFileAsync('git', ['clone', bare, local])
    await git(local, 'config', 'user.name', 'Test User')
    await git(local, 'config', 'user.email', 'test@example.com')

    await mkdir(path.join(local, 'notebooklm-resources'), { recursive: true })
    await writeFile(path.join(local, 'README.md'), 'init\n', 'utf8')
    await writeFile(path.join(local, 'unrelated.txt'), 'v1\n', 'utf8')
    await git(local, 'add', 'README.md', 'unrelated.txt')
    await git(local, 'commit', '-m', 'init')
    await git(local, 'push', '-u', 'origin', 'main')

    // Simulate another session leaving staged edits in the shared worktree
    await writeFile(path.join(local, 'unrelated.txt'), 'staged-by-other-session\n', 'utf8')
    await git(local, 'add', 'unrelated.txt')

    // Write a valid ready resource JSON in inbox
    const resPath = path.join(local, 'notebooklm-resources', '2026-1207-2240-test-topic.json')
    const payload = {
      resource_id: 'youtube-test123',
      producer_status: 'ready',
      content_summary: '摘要正文',
      boundary: '来源边界',
      source: { url: 'https://www.youtube.com/watch?v=test123', label: 'YouTube' },
      artifacts: { infographic: { url: 'https://example.com/a.png' } },
    }
    await writeFile(resPath, JSON.stringify(payload, null, 2) + '\n', 'utf8')

    const { stdout } = await execFileAsync('/bin/zsh', [PUBLISH_SH, '--resource-file', resPath], {
      env: { ...process.env, LAG_AI_MENTOR_ROOT: local },
    })
    assert.match(stdout, /已推送且远端回读确认 NotebookLM 资源：youtube-test123/)

    // 1. Remote origin/main must have the resource JSON and MUST NOT have the staged unrelated edit
    const remoteRes = await git(bare, 'show', 'main:notebooklm-resources/2026-1207-2240-test-topic.json')
    assert.equal(JSON.parse(remoteRes).resource_id, 'youtube-test123')
    const remoteUnrelated = await git(bare, 'show', 'main:unrelated.txt')
    assert.equal(remoteUnrelated, 'v1')

    // 2. Shared local index must remain completely untouched
    const stillStaged = await git(local, 'diff', '--cached', '--name-only')
    assert.equal(stillStaged, 'unrelated.txt')
    const stagedContent = await git(local, 'show', ':unrelated.txt')
    assert.equal(stagedContent, 'staged-by-other-session')
  } finally {
    await rm(root, { recursive: true, force: true })
  }
})
