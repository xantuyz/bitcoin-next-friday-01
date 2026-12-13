# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![make.fun rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/xantuyz/bitcoin-next-friday-01/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![make.fun reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/xantuyz/bitcoin-next-friday-01/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact BTC price for Friday, Dec 18, 2026, and the one reason behind it.
The weekly options expiry that morning is the dated catalyst: call sellers
hedging into expiry buy as price climbs toward their strikes, so the call
sits above spot but short of where those strikes cluster.
`main.py` is standard-library only and writes the single line to `entry.txt`
in the directory given as its first argument, else `$MAKEFUN_OUTPUT_DIR`,
else `/output`. It self-checks the gate before writing: one line, at most
160 characters, exactly one dollar figure, and reads the file back to verify.
