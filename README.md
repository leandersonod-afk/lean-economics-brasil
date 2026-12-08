# Lean Economics Brasil — Inteligência Macroeconômica e Supply Chain

<p align="center">
  <img src="assets/macro_supply_chain_monitor.svg" alt="Lean Economics Brasil Architecture" width="100%" />
</p>

<p align="center">
  <a href="README.en.md"><img src="https://img.shields.io/badge/Language-English-1d4ed8?style=flat-square" alt="English"/></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B%20Stdlib-3776AB?style=flat-square" alt="Python"/>
  <img src="https://img.shields.io/badge/Analytics-Macro%20%26%20Supply%20Chain-10b981?style=flat-square" alt="Macro"/>
  <img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square" alt="CI"/>
</p>

## Visão Geral
Arquitetura de inteligência econômica conectando **indicadores macroeconômicos e regionais** (inflação, juros, câmbio e frete) ao **Índice de Pressão de Custos de Suprimentos** para apoiar decisões de compras, estoques e planejamento orçamentário.

## Como Executar

```bash
python -m src.macro_supply_index
python -m unittest discover -s tests -v
```

> **Governança:** Zero arquivos `.env`, zero chaves de API e série de demonstração **100% sintética**.
