# Stage 1: Linux and the terminal

## Mini project: server health report

Write `health.sh` in this folder. It should:

- Print the date, logged-in user, disk usage, free memory and the top 5 processes by memory
- Save the output to `reports/health-YYYY-MM-DD-HH.txt`
- Print a WARNING line if disk usage is above 80%
- Run every hour through `cron`

## Done when

- [ ] `./health.sh` runs (it needs execute permission)
- [ ] At least 3 hourly reports appeared on their own via cron
- [ ] Changing the limit to 1% makes the warning appear

## Explain it

- What does `chmod +x` change, and why did the script not run without it?
- What does each part of your cron line mean?
- What does `|` do in your script?
