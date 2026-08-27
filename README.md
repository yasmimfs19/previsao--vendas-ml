# Previsão de Vendas com Machine Learning (Regressão Linear)

Projeto de estudo criado para praticar um fluxo completo de Machine Learning:
desde a geração e organização dos dados até o treinamento de um modelo preditivo simples.

## 🎯 Objetivo

Prever o total de vendas mensais com base no histórico de meses anteriores,
utilizando um modelo de Regressão Linear.

## ⚠️ Sobre os dados

Os dados utilizados neste projeto são **fictícios/sintéticos**, gerados
artificialmente para fins de estudo. Não representam vendas reais de nenhuma empresa.

## 🛠️ Tecnologias utilizadas

- **Python**
- **Pandas** — leitura, organização e agrupamento dos dados
- **Scikit-learn** — treinamento do modelo de Regressão Linear
- **Matplotlib** — visualização dos resultados

## 📊 O que o projeto faz

1. Gera uma base de dados fictícia de vendas diárias (2 anos de histórico)
2. Converte as datas para o formato correto e agrupa as vendas por mês
3. Cria uma coluna numérica sequencial representando cada mês
4. Treina um modelo de Regressão Linear com esse histórico
5. Prevê o valor de vendas do próximo mês (fora do histórico)
6. Gera um gráfico comparando os dados reais com a tendência calculada pelo modelo

## 📈 Resultado

O gráfico abaixo mostra os pontos reais de vendas mensais (em azul) e a linha de
tendência calculada pelo modelo:

![grafico](grafico.png)

## 🚀 Como rodar

```bash
pip install pandas scikit-learn matplotlib
python previsao.py
```

## 📚 Aprendizados

Este projeto foi meu primeiro contato prático com o fluxo de Machine Learning
supervisionado: preparação de dados, separação entre variável de entrada (X)
e variável alvo (y), treinamento (`fit`), previsão (`predict`) e visualização
dos resultados.
