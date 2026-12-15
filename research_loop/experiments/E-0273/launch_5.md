```launch
ok_to_launch: false
code_sha256: ca45041fa9274a903faff818b03878fba7e413748d931af85a9ce44952c798a4
issues:
- {where: "new_code4/gen273.py:main.one and new_code4/analyze273.py:fail_cat", registered: "For q8b rounds 4–5, count prompts over 20,480 tokens as context_overflow no-output rows and report them by task, seed, and round.", computed: "Generation has no context-overflow branch. If the serving error reaches the worker exception handler, the worker writes no unit row and the job fails. The analyzer has no context_overflow category or count, and the smoke does not exercise this case.", flip: "An overflowing prompt can block finalization and leave the cell without a verdict where the prereg requires a counted no-output outcome.", fix: "Emit a context_overflow row, preserve the unit in the paired accuracy and token accounting, and verify the no-output and overflow counts through finalization with an over-limit fixture."}
```