# Pi local gateway models

`models.json` defines a `local` provider for the OpenAI-compatible gateway at
`http://localhost:20128/v1`. Its 88 model IDs and limits come from the saved
`models-catalog.json` response.

`apiKey` is a Pi `!command` that reads `GIN_API_KEY` from `~/.hermes/.env`
(the same key Hermes uses for this gateway), so no secret lives in this repo.
`~/.pi/agent/models.json` is a symlink to this file. Select a model such as `local/coding` or `local/cx/gpt-6.1-sol` in Pi.
