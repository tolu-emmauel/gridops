# GridOps lab log

Newest entry at the top. Template and rules: Practice system tab of the curriculum.

## 2026-11-17 — Lab 0: workbench
**Goal:** set up Linux, Git, GitHub and a first CI pipeline
**What I did:** installed WSL Ubuntu + VS Code; created SSH key; made gridops repo; added a repo secret; wrote first workflow
**What broke:** 1) mkdir/cd showed no output  2) git clone: "not a valid repository name"  3) couldn't find Secrets  4) workflow didn't appear in Actions
**Why it broke:** 1) Linux is silent on success  2) pasted the full URL where only the username belonged  
3) was in account settings, not repo settings  4) file not saved and pushed
**Fix:** 1) pwd to confirm  2) copied the exact SSH address from GitHub  
3) repo → Settings → Secrets and variables  4) Ctrl+S, git push
**Break test:** none on purpose, but four real breaks above
**Electrical link:** SSH key and lock = a keyed isolator: only the holder of the key can operate it
**Proof:** commit link; Actions run showing the secret as ***
**STAR line:** This lab I had to setup my workbench, 
basically my Linux, git and Github, and my very first CI. 
I installed the WSL ubuntu and vS code, built my repository and wrote my first workflow. 
I was able to commit my work, use secrets to hide sensitive informatio that only I should have access to, and all systems were a go.

## 2026-11-28 — Lab 1: power logger service
**Goal:** run the power logger as a Linux service that starts on boot and restarts itself
**What I did:** wrote meter.py; checked the CSV with head, wc and awk; turned on systemd in WSL; wrote gridops-logger.service; enabled and started it; recorded the whole session with script
**What broke:**
1) awk average: terminal stuck at a `>` prompt; Enter did nothing
2) awk: "cannot open file data/power-log.csv: No such file or directory"
3) service file: "sudo: 3 incorrect password attempts", and the pasted block came out garbled (EOFtedBy=...)
4) typed my password after `sudo -v` on the command line: usage error, and the password ended up in my history and a comment
5) typed `~/.bash_history` on its own: "Permission denied"
6) typed `exit` twice: the first stopped the recording, the second closed Ubuntu
7) energy total reset to zero on restart; it only lived in memory.
8) the first kill didn't work. 
**Why it broke:**
1) a line cut short left a quote open, so Bash waited for the rest
2) the file is power_log.csv (underscore), not power-log (hyphen)
3) the sudo prompt appeared in the middle of the paste and swallowed lines; sudo wants the Ubuntu password, not Windows
4) passwords only go at a password prompt, never on the command line
5) the first word on a line is run as a command; a file name isn't a program
6) one exit ends script; a second exit ends the shell
7) I pasted the guide line sudo kill -9 <PID> with <PID> still in it, instead of the real process number. Linux couldn't run that, so nothing was killed until the version where i corrected it.
**Fix:**
1) Ctrl+C, then paste the exact command  2) Tab completion and ls data  3) `sudo -v` first, then paste the block  4) changed the Ubuntu password, removed the line with `history -d` and from the recordings  5) `code ~/.bash_history`  6) reopened Ubuntu; the recording was already saved 
7) replace placeholders like <PID> before running a command.
**Break test:** kill -9 on the logger process; systemd restarted it within about 5 seconds (Restart=always, RestartSec=5) 
**Electrical link:** auto-recloser: after a fault trips the circuit, it recloses by itself
**Proof:** logs/lab1-excerpt.txt, logs/lab1-journal.txt, commit link https://github.com/tolu-emmauel/gridops/commit/770e6d5
**STAR line:** While turning a simulated power meter into a self-restarting Linux service, I hit six faults, from an unclosed quote to a password exposed on the command line. I diagnosed each from the exact error, fixed it, rotated the exposed credential, and proved the service recovers on its own after a kill -9 within 5 seconds.
