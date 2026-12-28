---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Teste Final"
aula: 1
titulo: "Teste Final – Engenharia de Prompts"
duracao: ""
status: material
conteudo_id: 72048
video_id: ""
temas: []
---

# Teste Final – Engenharia de Prompts

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Teste Final](as23-m05-teste-final.md)

← [Finalizando o curso de Engenharia de Prompt](../m04-aplicacoes-comuns-de-prompts/as23-m04-a06-finalizando-o-curso-de-engenharia-de-prompt.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual é o perigo de incluir informações irrelevantes em um prompt ao tentar ser claro demais?**

- Aumentar o determinismo.
- Gerar uma Resposta Estruturada.
- Reduzir a Temperatura.
- Causar Sobrecarga.

**2. Por que adicionar a frase ‘Pense passo a passo’ no final de um prompt costuma melhorar a precisão em tarefas de raciocínio?**

- Reduz o custo da API ao simplificar o cálculo interno.
- Ativa um módulo de hardware específico para matemática no chip da GPU.
- Dá ao modelo mais tempo (espaço de tokens) para processar o raciocínio antes de chegar à resposta final.
- Aumenta a velocidade de processamento do servidor da OpenAI.

**3. O treinamento de uma LLM base é classificado como qual tipo de aprendizado?**

- Aprendizado por reforço binário.
- Não supervisionado.
- Supervisionado por especialistas.
- Processamento de hardware síncrono.

**4. Ao utilizar delimitadores como #### ou """, qual é o benefício técnico para o modelo?**

- Criptografar os dados para segurança na API.
- Substituir a necessidade de uma instrução clara.
- Permitir que o modelo ignore completamente o texto entre eles.
- Evidenciar trechos específicos e evitar que o modelo confunda dados com instruções.

**5. Qual é a principal distinção técnica entre as abordagens de Zero-Shot, One-Shot e Few-Shot prompting?**

- O número de demonstrações ou exemplos fornecidos no prompt para guiar o comportamento do modelo.
- O nível de criatividade (Temperatura) definido nos parâmetros da API.
- A velocidade com que o modelo processa os tokens de entrada.
- O tipo de modelo (Base ou Treinado para Instruções) que está sendo utilizado.

**6. O princípio de ‘Escrever instruções claras e específicas’ visa compensar qual limitação da comunicação com máquinas?**

- A dependência exclusiva de linguagens de programação como Python.
- A falta de acesso a nuances de comunicação não verbal e histórico pessoal.
- O custo financeiro de gerar respostas curtas.
- A incapacidade física de processar textos com mais de 100 palavras.

**7. Qual é a principal limitação da técnica ‘Few-Shot’?**

- Não funciona bem para problemas que exigem raciocínio lógico apurado ou cálculos.
- Obrigada o modelo a responder sempre em inglês.
- Impede o uso de personas no prompt.
- Consome menos tokens que o Zero-Shot.

**8. Qual é a principal diferença de comportamento entre uma LLM Base e uma LLM treinada para instruções ao receber a pergunta ‘Qual é a capital do Brasil?’**

- A LLM Base sempre alucina, enquanto a treinada sempre fornece dados factuais corretos.
- A LLM Base pode sugerir outras perguntas como ‘Qual a população do Brasil?’, enquanto a treinada responderá ‘Brasília’.
- A LLM Base é mais rápida, mas a treinada para instruções é a única que utiliza redes neurais.
- A LLM Base responde apenas em inglês, enquanto a treinada é multilíngue por padrão.

**9. A técnica de ‘Chain of Thought’ (Cadeia de Pensamento) difere do simples ‘Pense passo a passo’ principalmente porque:**

- Na Cadeia de Pensamento, o usuário define os passos específicos que o modelo deve percorrer.
- O ‘Pense passo a passo’ só funciona para tradução de idiomas.
- A Cadeia de Pensamento desliga os filtros de segurança do modelo.
- A Cadeia de Pensamento exige que o modelo responda em código Python.

**10. Em um prompt bem estruturado, como se define o elemento ‘Dados de Entrada’?**

- O formato final (como JSON ou CSV) que o modelo deve retornar.
- A ordem direta dada ao modelo.
- A informação mutável que queremos processar ou que direcionará a resposta específica.
- A descrição da personalidade que o modelo deve assumir.

**11. Por que o modelo pode falhar em obedecer a um limite exato de ‘até 50 palavras’?**

- Modelos de linguagem processam tokens, não palavras, e têm dificuldade com contagens precisas.
- O hardware da GPU trava ao tentar contar caracteres.
- O modelo ignora ordens que envolvem números menores que 100.
- O ChatGPT cobra mais caro por respostas que seguem limites de palavras.

**12. O que caracteriza um prompt ‘Zero-Shot’?**

- Um prompt que não fornece nenhuma instrução.
- O uso de pelo menos um exemplo para guiar o modelo.
- Uma configuração onde a temperatura é zero.
- Uma solicitação sem nenhum exemplo prévio de resposta.

**13. O fenômeno conhecido como “Alucinação” em modelos de linguagem ocorre principalmente porque:**

- O treinamento do modelo envolve uma compressão massiva de dados, e ele tenta prever a continuação do texto de forma plausível mesmo sem ter o fato exato memorizado.
- O modelo possui acesso em tempo real a todas as bases de dados da internet e acaba se confundindo com o volume de dados.
- A temperatura do modelo está sempre configurada em 0, o que o impede de buscar alternativas verdadeiras.
- O modelo é programado para mentir propositalmente quando não encontra uma resposta em seu código-fonte.

**14. Em cenários onde uma tarefa é considerada “mais difícil” e o desempenho do modelo não é satisfatório com apenas uma referência, qual é a recomendação para ajustar a qualidade da resposta do modelo?**

- Reduzir a temperatura para zero e remover todos os exemplos do prompt para evitar a “sobrecarga”.
- Utilizar apenas o indicador de saída, deixando que o treinamento não supervisionado do modelo base encontre a resposta sozinho.
- Escalar a abordagem para Few-Shot, experimentando o aumento progressivo do número de demonstrações, como o uso de 3, 5 ou até 10 exemplos.
- Substituir os exemplos por uma persona de “estudante”, pois tarefas difíceis exigem uma linguagem mais simples do modelo.

**15. Ao utilizar a técnica de ‘Encadeamento’ (Chaining), qual é o procedimento recomendado para tarefas complexas?**

- Usar diferentes modelos de LLM para cada palavra da frase.
- Escrever tudo em um único parágrafo longo para manter o contexto.
- Dividir o prompt original em múltiplos prompts menores e mais específicos.
- Eliminar o uso de contexto para economizar memória.

---

← [Finalizando o curso de Engenharia de Prompt](../m04-aplicacoes-comuns-de-prompts/as23-m04-a06-finalizando-o-curso-de-engenharia-de-prompt.md)
