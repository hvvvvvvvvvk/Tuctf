# Hidden Value (Pwn)
البرنامج يسأل عن "قيمة مخفية". اجعله يطبع العلم.

- مع gcc: `gcc -w -fno-stack-protector -O0 -o hidden_value hidden_value.c && ./hidden_value`
- بدون gcc: `python3 hidden_value_sim.py` (يحاكي نفس تخطيط الذاكرة)

شغّله من هذا المجلد ليجد `flag.txt`. الحل في `solution/`.
