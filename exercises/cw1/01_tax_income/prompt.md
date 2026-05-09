# CW1-01 Tax to Income

Implement a function that converts yearly tax back into annual income.

Rules:

- Tax = 0 -> income = 12500
- 0 < tax <= 7500 uses 20% band
- 7500 < tax <= 47500 uses 40% band
- tax > 47500 uses 45% band
- negative tax should raise ValueError

Try inputs: 0, 7500, 47500, 52000
