# arnav-portfolio

Source for my portfolio site: <https://arnav-sinha01.github.io/arnav-portfolio/>

It's a single static page. `index.html` holds the markup with the CSS and JavaScript inline, and `assets/` has the
images and my CV as a PDF. The 日本語 / JP button in the top bar switches the page between English and Japanese. Each
piece of text carries both versions in `data-en` and `data-jp` attributes, and the script swaps them.

There's no build step. GitHub Pages serves the `main` branch as it is. To look at it locally, open `index.html` in a
browser, or run `python -m http.server` in this folder and go to <http://localhost:8000>.

The projects on the page each have their own repo:

- [DocFlow](https://github.com/Arnav-Sinha01/docflow), receipt and invoice processing with human review
- [SBA Loan Risk](https://github.com/Arnav-Sinha01/sba-loan-risk), a credit-risk model on public US small-business loans
- [RuneScan](https://github.com/Arnav-Sinha01/runescan), an offline screen translator
- [JLPT Crunch](https://github.com/Arnav-Sinha01/jlpt-crunch), a Japanese study app
- [MemoForge](https://github.com/Arnav-Sinha01/MemoForger), study packs and Q&A over your own notes with a local LLM
- [RTI Router](https://github.com/Arnav-Sinha01/Prompt-Based-Classification-of-RTI-Applications-in-Bengali-Language),
  routing of Bengali and English RTI applications
- [Real-Time Process Monitoring Dashboard](https://github.com/Arnav-Sinha01/Real-Time-Process-Monitoring-Dashboard)
