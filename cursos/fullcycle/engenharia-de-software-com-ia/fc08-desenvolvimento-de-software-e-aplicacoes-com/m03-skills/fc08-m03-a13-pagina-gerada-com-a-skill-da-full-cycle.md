---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 13
titulo: "Página gerada com a Skill da Full Cycle"
duracao: "03:17"
status: transcrita
conteudo_id: 17532
video_id: "67a11b6d-f89c-44da-afb7-341a5fb77192"
temas: []
---

# Página gerada com a Skill da Full Cycle

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Skill Personalizada da Full Cycle](../m03-skills/fc08-m03-a12-skill-personalizada-da-full-cycle.md) · [Progressive disclosure](../m03-skills/fc08-m03-a14-progressive-disclosure.md) →

## Resumo da plataforma

### Acionamento da Skill com um prompt simples
Um prompt curto pode produzir um resultado útil quando a Skill já encapsula contexto suficiente sobre design, estrutura e referências do projeto. Retomando o uso de Skills já estabelecido, o ganho aqui não está em explicar novamente o mecanismo de ativação, mas em observar o efeito prático: mesmo com instruções pouco detalhadas, o agente consegue inferir uma solução alinhada ao padrão esperado. Isso reduz a dependência de prompts longos e desloca a inteligência da execução para a Skill.

### Uso de referências visuais na geração
A presença do logo em SVG e de uma screenshot como referência melhora a fidelidade visual da página gerada. Em vez de depender apenas de descrição textual, o agente passa a trabalhar com artefatos concretos da interface, o que ajuda a reproduzir cores, composição, menu e elementos visuais com mais consistência. Esse padrão é especialmente valioso quando a tarefa exige aderência à identidade visual da empresa.

### Estrutura da entrega gerada
A solução foi produzida como um único arquivo `index.html`, com uso de HTML e possibilidade de apoio de Tailwind para acelerar a composição visual. Além da página em si, o agente também disponibilizou um servidor simples em Python na porta `8822`, permitindo validar o resultado imediatamente em `localhost:8822`. Isso transforma a geração em algo verificável, não apenas em código estático sem execução.

### One-shot com qualidade suficiente para prototipação
One-shot não elimina a necessidade de especificação, mas já entrega bastante valor quando a Skill orienta a execução. O resultado mostra uma página de boas-vindas com logo, mesmas cores da plataforma, menu no topo, footer e detalhes de interface como animação em botão, tudo sem microgerenciamento do prompt. Para prototipação, páginas institucionais e primeiras versões de interface, esse nível de autonomia acelera muito o fluxo.

### Skills como encapsulamento de conhecimento recorrente
Conhecimento específico de negócio, convenções visuais, padrões de layout e tarefas repetitivas podem ser convertidos em Skills reutilizáveis. Quando a IA “apanha” repetidamente nos mesmos pontos, isso costuma indicar que falta uma Skill ou uma referência estruturada para aquele domínio. O valor prático está em transformar fragilidade recorrente em capacidade operacional padronizada.

### Qualidade do resultado depende da condução
A Skill melhora muito a base de execução, mas a qualidade final ainda cresce quando há melhor condução, especificação mais clara e prompt mais bem formulado. O experimento mostra que até um pedido escrito de forma informal já produz algo impressionante, porém isso não substitui refinamento quando o objetivo é produção real. A combinação mais forte é Skill bem desenhada com instruções objetivas e contexto suficiente.

## Transcrição

**[00:01]** Bom, pessoal, agora chegou a hora da verdade, tá? O que acontece é o seguinte, eu criei um prompt, acabei de digitar, seu objetivo é criar uma página web de boas-vindas ao aluno que acessar a plataforma de cursos da Full Cycle, use a identidade visual da plataforma para fazer isso, mantenha um menu no topo, igual da plataforma, no centro uma página de mensagem linda de boas-vindas, pode fazer normalmente usando HTML, Tailwind, se você quiser, para facilitar, disponibilize essa página em um servidor simples, em Python, na porta 8822, para eu visualizar, ou seja, localhost 8822, o arquivo é index.html. Pode ver que... Eu digitei de qualquer jeito, mas estou dando um Enter aqui só pra gente ver. Ponto importante aqui, Skills. Tá vendo que ele acabou de carregar a nossa Skill aqui? Então, olha só que interessante. Isso aqui, galera, é o que muda o jogo. Saber que ele vai fazer baseado na Skill que a gente tem aqui. E olha só que interessante, deixa eu verificar o logo em SVG aqui.

**[01:04]** Então, e a screenshot para referência. Então, isso aí para a gente é importante, a gente tem mais ou menos ideia de como que ele está fazendo, de como que ele está trabalhando e tudo mais. Então, vamos ver como é que ele vai resolver criar. Eu nem dei muito detalhe, então assim, foi um prompt bem sem vergonha que eu acabei colocando aqui, mas vamos ver o resultado final que ele acaba gerando, porque uma forma ou de outra, ele carregou a skill. Então, toda vez que isso acontece, isso aí já ajuda bastante. Então, ele está subindo o servidor. O servidor está rodando na porta 8822. Então, eu vou botar Open Browser, localhost 2.8822, acho que é html, né? Ele está aqui. Calma, galera, que é o zoom. Olha isso aqui, galera.

**[01:55]** simplesmente criou a página. Entendeu? Seguindo, usando o nosso logo, as mesmas cores, o menuzinho com aquele mesmo padrão, o footer, o botão, a animaçãozinha aqui no botão e etc. Ou seja, Com o One Shot, e não ficar, obviamente, como que eu posso dizer, totalmente no detalhe, já dá pra perceber como que você consegue explorar e fazer coisas absolutamente fantásticas. principalmente se você souber conduzir, ter uma especificação, usar um prompt decente, etc. Eu escrevi aqui de qualquer jeito somente para você ter uma ideia. Então, ele gerou um único arquivo HTML, inclusive, em minutos ali. Então, isso faz muita diferença, pessoal.

**[02:46]** Novamente, eu coloco ali para você cozinhar seus miolos, aonde você pode enfiar skills, tarefas que você faz todo dia, coisas que a IA fica apanhando o tempo inteiro, conhecimento específico do seu negócio, da sua empresa, do design, das convenções, tudo isso dá para virar skill. Então, pense com carinho, porque o nosso próximo passo é saber criar as nossas skills. Então, a gente vai falar sobre isso. Legendas pela comunidade Amara.org

---

← [Skill Personalizada da Full Cycle](../m03-skills/fc08-m03-a12-skill-personalizada-da-full-cycle.md) · [Progressive disclosure](../m03-skills/fc08-m03-a14-progressive-disclosure.md) →
