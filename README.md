# Does phase help stimulated photon addition?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each, including equal supervision and computing resources).

[29-page note](proof.pdf) · [Source](proof.md) · [Audit](log.md) · [Selected development records](development.jsonl)

An excited atom receives N−1 photons. Can complex envelopes beat the best pair of signed real envelopes for concentrating all N photons in one temporal mode? The question in Section 1 remains open in this submission. All accompanying results are for review.

- Sections 3–6: the exact transfer formula and the strict finite gap.
- Sections 7–16: the lower bound on loss using the radiation before a stopping time and two residual components.
- Sections 17–25: matching real pulse family, including the correction at the end of the pulse.
- Sections 26–29: two-photon reduction, checking criteria, literature and exact rational examples.

## Run the checks

Tested on Python 3.12.3. Keep assertions enabled.

```sh
python -m pip install sympy==1.14.0 numpy==2.5.5 scipy==1.18.1
python -B fidelity.py
python -B coefficients.py
python -B pairs.py
python -B pulse.py
```

[fidelity.py](fidelity.py) computes an exact probability for each trial in Section 29. Example:

```python
from fidelity import x, I, poly, fidelity
print(fidelity(3, poly(x+I*x**2), poly(1+I*x)))  # 1231310293/3288334336
```

The polynomial argument here is exp(−r), with r in lifetime units. The program normalizes both pulses. A rational witness is a lower bound only. [coefficients.py](coefficients.py) checks symbolic algebra. [pairs.py](pairs.py) and [pulse.py](pulse.py) are independent numerical diagnostics; the two computations approach 0.0478937156 from the pair variance and adjusted pulses respectively. No script certifies the infinite-dimensional optimum.

PDF: Pandoc, pdflatex and [layout.tex](layout.tex), A4, 12 pt newtxtext and 1.15 inch margins.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
