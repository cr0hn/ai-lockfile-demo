# ai-lockfile demo

This is the demo of [ai-lockfile](https://github.com/cr0hn/ai-lockfile): a lockfile for the AI side of a
project (models, tools, MCP servers, prompts), checked in the build.

The project is a small Pydantic AI agent with two tools and one MCP server. `ai.lock` records what it
uses and carries a policy: no tool may run processes or evaluate code, models must be pinned, and no
change above medium risk.

The [workflow](.github/workflows/ai-lockfile.yml) runs `cr0hn/ai-lockfile@v0`, writes the report to the
job summary and uploads SARIF to GitHub Code Scanning.

The open pull request makes risky changes on purpose, so you can see the check fail. It is not meant to be merged.

```sh
uvx ai-lockfile verify   # does the project still match ai.lock?
```
