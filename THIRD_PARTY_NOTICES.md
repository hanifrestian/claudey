# Third-party notices

Claudey includes work from the projects below. Each keeps its own license.

## free-claude-code

Claudey is a fork of [free-claude-code](https://github.com/Alishahryar1/free-claude-code)
by Ali Khokhar, taken at commit `e0e45a6` (2026-08-04) under the MIT License.
Its copyright notice is kept in [LICENSE](LICENSE).

## OmniRoute

[OmniRoute](https://github.com/cheaper-inference/OmniRoute), MIT License.
`src/claudey/core/secret_crypto.py` ports its `enc:v1:` key envelope so the
format stays compatible. The fallback-chain grammar, combos and provider
health model (`config/model_refs.py`, `config/combos.py`,
`application/health.py`, `application/failover.py`) follow its design.

```
MIT License

Copyright (c) 2026 Cheaper Inference - Created by Diego Souza https://github.com/diegosouzapw

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## shadcn/ui

[shadcn/ui](https://github.com/shadcn-ui/ui), MIT License, Copyright (c) 2023
shadcn. The components in `src/claudey/api/admin_static/admin-ui/src/components/ui/shadcn/`
are adapted from it onto Claudey's design tokens. The MIT permission notice
above applies, with this copyright line.

## Tremor

[Tremor](https://github.com/tremorlabs/tremor), Apache License 2.0.
`src/claudey/api/admin_static/admin-ui/src/components/ui/shadcn/bar-list.tsx`
is adapted from Tremor's BarList, with changes. The license text is in [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt).

## LobeHub Icons

[@lobehub/icons](https://github.com/lobehub/lobe-icons), MIT License,
Copyright (c) 2023 LobeHub. The provider logos in
`src/claudey/api/admin_static/logos/` are taken from it. The MIT permission
notice above applies, with this copyright line. Each logo is a trademark of
its owner and is used only to identify that provider.
