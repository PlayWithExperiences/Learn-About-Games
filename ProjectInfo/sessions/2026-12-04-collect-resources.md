
修复后的实测清单（都在真实工作本、不耗 claim）：

| 场景 | 结果 |
|---|---|
| 4 条选中（含重复来源的两张），隔离另一条目标 | 4 次点击收敛，`ISOLATED` |
| 目标已在选中态 | `PASSES_USED: 0`，直接 `ISOLATED` |
| 目标不存在 | `ISOLATE_FAIL` 后 `CLEANUP: cleared 2 | still checked 0` |
| `--keep-alias`（视频 id + 真实标题） | 收敛到只剩目标 |
| `--dry-run` | 只读，不动界面 |
| 视频驱动 `--max 0` | 正常收尾 |

顺带发现（不是缺陷）：工作本里 `'Real World Level Design' & 'Playgrounds and Level Design'` 的实际标题比目录标题多一个末尾单引号，所以 `--keep-alias` 只在完全同名时生效——这正是「exact only」的设计，可靠路径仍是 URL 占位卡用视频 id 匹配。
