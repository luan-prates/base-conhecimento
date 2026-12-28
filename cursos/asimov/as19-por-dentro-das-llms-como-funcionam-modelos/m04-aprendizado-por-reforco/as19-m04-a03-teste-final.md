---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Aprendizado por reforço"
aula: 3
titulo: "Teste final"
duracao: ""
status: material
conteudo_id: 70629
video_id: ""
temas: []
---

# Teste final

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Aprendizado por reforço](as19-m04-aprendizado-por-reforco.md)

← [DeepSeek, AI Leaderboard e fechamento](../m04-aprendizado-por-reforco/as19-m04-a02-deepseek-ai-leaderboard-e-fechamento.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Durante o SFT, por que são introduzidos tokens especiais como <im_start> e <im_end>?**

- Para permitir que o modelo use ferramentas externas automaticamente
- Para ativar o modo matemático do modelo
- Para reduzir o tamanho do vocabulário
- Para indicar à rede as fronteiras de cada mensagem na conversa

**2. O que o processo de tokenização produz?**

- Sequências matemáticas usadas para benchmarking
- Código binário diretamente interpretável pelo modelo
- Unidades numéricas que representam fragmentos de texto
- Palavras inteiras agrupadas como unidades fixas

**3. Por que pedir “pense passo a passo” melhora as respostas do modelo?**

- Porque ativa uma função interna exclusiva de modelos grandes
- Porque o modelo passa a acessar bancos de dados externos
- Porque aumenta a probabilidade de gerar tokens que constroem raciocínio útil antes da conclusão
- Porque força o modelo a reduzir o número de tokens gerados

**4. Sobre modelos base (base models), assinale a alternativa correta:**

- Eles tendem a alucinar porque apenas simulam padrões da internet
- Eles têm acesso a ferramentas externas por padrão
- Eles já sabem seguir instruções e agir como assistentes
- Eles são treinados exclusivamente com dados sintéticos

**5. No processo de Reinforcement Learning explicado nas aulas, qual é o critério usado para selecionar respostas que devem ser reforçadas?**

- Respostas corretas que usaram menos tokens
- Respostas produzidas na primeira tentativa
- Respostas que se parecem com explicações humanas
- Respostas mais longas, independentemente da precisão

**6. Qual é o papel do Supervised Fine-Tuning?**

- Criar dados sintéticos para melhorar a matemática do modelo
- Transformar um modelo base em um assistente capaz de seguir instruções
- Substituir totalmente o pretraining
- Diminuir o tamanho do modelo e otimizar tokens

**7. O que tornou o DeepSeek R1 um modelo marcante na área?**

- Ele dispensou completamente o supervised fine-tuning
- Ele utilizou apenas dados visuais para treinamento
- Ele atingiu desempenho excepcional em tarefas de raciocínio usando uma variação de RL e cadeias de pensamento
- Ele eliminou a necessidade de tokenização

**8. Como o SFT ajuda a reduzir alucinações?**

- Substituindo exemplos incorretos por respostas como “Não sei” em casos de incerteza
- Ocultando perguntas sensíveis do treinamento
- Removendo qualquer tipo de resposta aberta
- Limitando o modelo a apenas 2.000 tokens de contexto

**9. O que é o pretraining em um modelo de linguagem?**

- A fase em que o modelo usa ferramentas externas, como mecanismos de busca
- O treinamento específico para matemática, lógica e programação
- A etapa em que o modelo aprende a seguir instruções humanas
- O processo de treinar a rede para prever o próximo token usando grandes quantidades de texto

**10. O Common Crawl é utilizado na etapa de pré-treinamento para:**

- Armazenar dados sensíveis e privados para análise posterior
- Extrair código-fonte e arquivos multimídia para treinar modelos multimodais
- Fornecer grandes volumes de texto bruto que serão refinados antes do treinamento
- Calcular parâmetros de inferência usados durante execução

---

← [DeepSeek, AI Leaderboard e fechamento](../m04-aprendizado-por-reforco/as19-m04-a02-deepseek-ai-leaderboard-e-fechamento.md)
