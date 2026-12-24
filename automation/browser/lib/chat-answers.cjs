// Shared selector for an assistant answer in the NotebookLM chat history.
//
// 2026-12-24: the summary suspect-term guard sent a short verification question. The old
// ask/extract pair counted only "message-content" elements that contained 来源边界 and were
// longer than 800 chars, so it never saw the short verification reply (1,344 chars, no
// 来源边界). The reply existed and confirmed the source mentioned Fallout, yet the item was
// recorded as failed after a 7-minute extract timeout. User prompts share the message-content
// class too; only assistant cards carry to-user-message-inner-content.
const ANSWER_SELECTOR = '[class*="message-content"][class*="to-user-message-inner-content"]';

module.exports = { ANSWER_SELECTOR };
