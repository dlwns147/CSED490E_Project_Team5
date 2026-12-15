```launch
ok_to_launch: false
code_sha256: 8ff9f4cebf1377ba25e4533e175cd35d3336b8662a3da3d05d8d90d34a167b04
issues:
- {where: "new_code8/ref273.py / new_code8/lane273.sh / new_smoke8/ref_rows_q{4,8}b.json", registered: "Verify that the rebuilt OptiBench FACT-1 through FACT-5 inputs produce the reference input-token counts on the loaded runtime for both models.", computed: "All ten OptiBench prompt hashes match and the stored regrades agree. The CPU replay copies existing token counts and records server_queried=false and tokens_match=null. The live smoke lane still defaults to MAMO only.", flip: "A server-side tokenization or chat-template mismatch on the OptiBench FREE prompts could change the charged-token estimand and pass the current reference check.", fix: "Run the live reference check with --tasks mamo,optibench for both models and record server-reported prompt-token equality for each OptiBench prefix."}
```