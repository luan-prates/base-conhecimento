---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Introdução"
aula: 3
titulo: "Atualização importante: o Playground da OpenAI mudou"
duracao: ""
status: material
conteudo_id: 74631
video_id: ""
temas: []
---

# Atualização importante: o Playground da OpenAI mudou

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Introdução](as23-m01-introducao.md)

← [Conceitos Gerais de LLMs](../m01-introducao/as23-m01-a02-conceitos-gerais-de-llms.md) · [Os princípios de um bom prompt](../m01-introducao/as23-m01-a04-os-principios-de-um-bom-prompt.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Conteúdo

Quando este curso foi lançado, o Playground da OpenAI era uma forma bastante direta de testar prompts e observar o comportamento dos modelos. Hoje, ele continua existindo dentro da **API Platform** da OpenAI, mas está inserido em uma plataforma mais ampla, voltada não apenas para testes isolados de prompt, mas também para **projetos, controle de uso, orçamento e construção de aplicações e agentes**. Em outras palavras, o ambiente deixou de ser apenas um espaço simples de experimentação e passou a fazer parte de um ecossistema mais completo para desenvolvimento com IA.

Outro ponto importante é que a **cobrança do ChatGPT e a cobrança da API da OpenAI são separadas**. Isso significa que ter um plano como Plus, Pro ou Business no ChatGPT não libera automaticamente o uso do Playground da plataforma de API. Para usar a OpenAI Platform, você precisa olhar especificamente para o faturamento da API.

Na prática, isso também afeta o acesso ao Playground. Atualmente, só é possível utilizá-lo depois de configurar o faturamento da conta da API. Uma das formas mais comuns de fazer isso é pelo modelo de **créditos pré-pagos**, e a própria OpenAI informa que a compra inicial mínima desses créditos é de **US$ 5**. Além disso, a plataforma trabalha com projetos, o que significa que uso, permissões e orçamento podem ser organizados por projeto.

Por isso, se você abrir a plataforma hoje e perceber que ela está diferente do que aparece nas aulas gravadas, saiba que isso é esperado. A ideia central do curso continua válida, testar prompts, comparar respostas e ajustar instruções, mas a interface e a lógica de acesso mudaram com o tempo.

#### O que fazer então?

Mesmo com essa mudança, você não ficou sem opções para praticar engenharia de prompts. Hoje, existem outras ferramentas muito úteis para esse tipo de exploração, especialmente para quem quer testar instruções, comparar saídas e fazer ajustes finos sem depender apenas da OpenAI.

As duas alternativas mais recomendadas para este momento são:

- **Google AI Studio**
- **Groq Playground**

##### 1. Google AI Studio

O **Google AI Studio** é hoje uma das melhores alternativas para quem quer testar prompts de forma prática. O próprio Google o apresenta como uma das formas mais rápidas de começar a usar os modelos Gemini, e a ferramenta oferece uma experiência bastante adequada para experimentação. Além disso, o uso do AI Studio no navegador é informado pelo Google como **gratuito nas regiões disponíveis**.

Um ponto forte do AI Studio é que ele oferece um painel de configurações bastante útil para quem está estudando engenharia de prompts. Nesse painel, é possível ajustar parâmetros do modelo, mexer em configurações de segurança e também ativar recursos como **structured output, function calling, code execution e grounding**. Isso faz com que a ferramenta não sirva apenas para “conversar com o modelo”, mas também para testar cenários mais controlados e mais próximos do uso real em aplicações.

Outro aspecto interessante é que o ecossistema Gemini hoje trabalha com recursos de **thinking**, isto é, modelos com capacidade de raciocínio mais explícita para tarefas complexas. Isso torna o AI Studio especialmente útil para comparar como pequenas mudanças no prompt influenciam a qualidade do raciocínio, da estrutura e da resposta final.

De forma geral, o Google AI Studio é uma ótima escolha para quem quer:

- testar prompts de graça;
- ajustar parâmetros com mais controle;
- explorar modelos Gemini;
- praticar saídas estruturadas e experimentos mais avançados.

Link para acessar o Google AI Studio: [https://aistudio.google.com/prompts/new_chat](https://aistudio.google.com/prompts/new_chat)

##### 2. Groq Playground

O **Groq Playground** também é uma excelente alternativa para exploração de prompts. O grande diferencial da Groq é a **velocidade de inferência**, que a empresa destaca como um dos pilares da plataforma. A documentação também enfatiza a compatibilidade com o ecossistema da OpenAI, o que facilita bastante a adaptação de fluxos e a familiaridade de quem já estudou prompts em ambientes parecidos.

Hoje, a Groq informa que oferece uma **camada gratuita** para começar, com possibilidade de upgrade conforme a necessidade cresce. Para quem está estudando, isso é bastante útil, porque permite experimentar sem entrar imediatamente em uma estrutura mais pesada de cobrança.

Em termos de controle, a Groq oferece suporte a parâmetros importantes para engenharia de prompts, como **temperature**, **top_p** e **max_output_tokens**, além de recursos como **JSON Object Mode**, **JSON Schema Mode**, **tool use** e controle de **reasoning format** em modelos compatíveis. Isso faz do Playground uma boa opção para testar prompts mais técnicos e observar como o modelo responde em cenários estruturados.

Outro detalhe importante: o catálogo da Groq é voltado principalmente para **modelos abertos e sistemas compatíveis**, incluindo famílias como Llama, Qwen, Gemma e também modelos abertos como **GPT-OSS**. Então, o foco aqui não é reproduzir exatamente a experiência dos modelos fechados da OpenAI, e sim oferecer um ambiente muito rápido para experimentação com modelos modernos.

De forma geral, o Groq Playground é especialmente interessante para quem quer:

- testar prompts com muita velocidade;
- repetir experimentos várias vezes em sequência;
- explorar modelos abertos;
- trabalhar com JSON, raciocínio e tool use em um ambiente ágil.

Link para acessar o Groq Playground: [https://console.groq.com/playground](https://console.groq.com/playground)

#### Qual alternativa usar?

Se o seu objetivo for usar uma ferramenta com experiência muito boa para experimentação gratuita e com bastante controle de configuração, o **Google AI Studio** tende a ser a melhor porta de entrada.

Se o seu objetivo for fazer muitos testes rapidamente e sentir na prática como a velocidade influencia o processo de iterar prompts, o **Groq Playground** costuma ser uma escolha excelente.

Já o **Playground da OpenAI** continua sendo relevante quando você quer testar especificamente os modelos e recursos da própria OpenAI dentro da plataforma da API, mas agora ele exige mais atenção à estrutura de projetos e faturamento do que exigia quando o curso foi gravado.

#### Conclusão

A mudança no Playground da OpenAI não invalida o aprendizado do curso. O que mudou foi principalmente o **ambiente de acesso** e a **forma de usar a ferramenta**, não o princípio da engenharia de prompts. Continuam valendo as mesmas boas práticas: testar instruções, comparar respostas, ajustar contexto, definir formato de saída e iterar até chegar a um comportamento melhor do modelo.

Por isso, ao longo do curso, você pode seguir dois caminhos:

- usar a OpenAI Platform, caso queira continuar no ecossistema da OpenAI e esteja com o faturamento configurado;
- ou utilizar alternativas como **Google AI Studio** e **Groq Playground**, que hoje são ótimas opções para praticar e evoluir na construção de prompts.

---

← [Conceitos Gerais de LLMs](../m01-introducao/as23-m01-a02-conceitos-gerais-de-llms.md) · [Os princípios de um bom prompt](../m01-introducao/as23-m01-a04-os-principios-de-um-bom-prompt.md) →
