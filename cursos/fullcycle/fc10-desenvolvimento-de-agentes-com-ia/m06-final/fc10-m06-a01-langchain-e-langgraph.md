---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Final"
aula: 1
titulo: "LangChain e LangGraph"
duracao: ""
status: material
conteudo_id: 18555
video_id: ""
temas: []
---

# LangChain e LangGraph

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Final](fc10-m06-final.md)

← [Exemplo de aplicação WEB com os agentes](../m05-workflows/fc10-m05-a15-exemplo-de-aplicacao-web-com-os-agentes.md) · [Dicas de desenvolvimento de agentes usando IA](../m06-final/fc10-m06-a02-dicas-de-desenvolvimento-de-agentes-usando-ia.md) →

## Conteúdo

Langchain e LangGraph  

 Existem outros dois frameworks muito conhecidos e utilizados no mercado para a criação de agentes de IA, que são o LangChain e o LangGraph. 

 Podemos fazer uma analogia de que o LangGraph é semelhante ao Workflow do ADK, assim como o LangChain é a parte simples do ADK para criar agentes. Na verdade, o LangChain é construído em cima do LangGraph, permitindo não se preocupar com certos detalhes de arquitetura dos agentes que teríamos que resolver na mão ao usar o LangGraph diretamente. 

 O LangGraph é o runtime de baixo nível: declaramos explicitamente os nós, as arestas e o estado que trafega entre eles. O roteamento, os loops e os pontos de aprovação humana são decisões nossas, tomadas antes da execução. Em troca desse trabalho, ganhamos execução durável — se o processo cair no meio, ele retoma exatamente de onde parou. 

 O LangChain entrega o loop de agente já pronto: passamos o modelo, as ferramentas e a instrução, e ele cuida do ciclo de raciocínio, chamada de tool e parada. Quando precisamos customizar algo, não descemos para o grafo — usamos middlewares, pontos de extensão antes e depois da chamada do modelo, em volta das ferramentas ou do agente inteiro. É o mesmo papel dos callbacks no ADK. 

 A recomendação é a mesma dos dois lados: comece pelo agente simples e desça para o grafo apenas quando o processo de negócio exigir sequência garantida e caminhos de execução auditáveis. 

 No material didático do curso, temos um espelho em LangChain e LangGraph de tudo o que foi desenvolvido com ADK.

---

← [Exemplo de aplicação WEB com os agentes](../m05-workflows/fc10-m05-a15-exemplo-de-aplicacao-web-com-os-agentes.md) · [Dicas de desenvolvimento de agentes usando IA](../m06-final/fc10-m06-a02-dicas-de-desenvolvimento-de-agentes-usando-ia.md) →
