# PC-11505 — Physical gaps at prescribed arrival indices

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Seven-page proof](submission/proof.pdf) · [Source](submission/proof.md) · [Verification log](log.md) · [Selected timestamped actions](trace/actions.jsonl) · [Diagnostic output](check_output.txt)

In the simultaneous directed model with critical Poisson initial counts and fixed finite positive sleep rate, the $i$th gap $G_i$ has upper tail at most $C/\sqrt t$ for every $i$ and $t\ge1$. For any $a>0$ there is a matching lower bound $c_a/\sqrt t$ whenever also $t\ge a i^2$. Almost surely $\liminf G_i=0$, $\limsup G_i/i^2=\infty$, and $\limsup\log G_i/\log i=2$. The large-ratio ageing envelopes have order $(1+x)^{-1/2}$. The precise marginal limit and the fixed-ratio ageing limit remain open.

Our result extends [Kuang, #9135](https://github.com/OpenRSI-Foundation/physics-commons/issues/9135) by addressing specified indices and the upper decay order at large ratios. The references at the end of the proof include the problem card, the original papers and the pinned earlier submission.

The analytical argument is in the proof. A supplemental Python 3 standard-library file checks finite instances of the backward thresholds, partial histories and their continuation, reflection probabilities, and errors in indexing or signs. From this directory use

```sh
python3 -B submission/check.py
pandoc -V fontfamily=amsfonts submission/proof.md -o submission/proof.pdf
```

Tools included OpenAI Codex (gpt-6.3-astra high), Python, Pandoc, pdfLaTeX, Poppler and GitHub tools.
