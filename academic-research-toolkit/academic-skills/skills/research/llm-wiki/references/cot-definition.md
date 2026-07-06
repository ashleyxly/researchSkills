# Chain of Thought (CoT) Definition

Source: https://www.promptingguide.ai/zh/techniques/cot (Prompt Engineering Guide)

## What is CoT?

Chain of Thought (CoT) is a prompt engineering technique that enhances large language models' reasoning abilities by having them generate intermediate reasoning steps instead of directly outputting the final answer.

## Key Types

1. **Few-Shot CoT Prompting**: Provide examples with reasoning steps
2. **Zero-Shot CoT Prompting**: Just add "Let's think step by step" to the prompt
3. **Auto-CoT**: Automatically generate diverse reasoning chains using LLMs

## When to Use

- Math reasoning
- Commonsense reasoning
- Symbolic reasoning
- Any complex task requiring multi-step thinking

## Key Insight

CoT is an emergent ability that only appears in sufficiently large language models.

---

# Browser Tool Usage Tip

When `browser_snapshot` only shows navigation/sidebar elements instead of main page content, use `browser_console` with:

```javascript
document.body.innerText
```

This extracts the full text content of the page reliably.

Also, clicking links via `browser_click` can sometimes be unreliable; prefer direct navigation via `browser_navigate` with the full URL when possible.
