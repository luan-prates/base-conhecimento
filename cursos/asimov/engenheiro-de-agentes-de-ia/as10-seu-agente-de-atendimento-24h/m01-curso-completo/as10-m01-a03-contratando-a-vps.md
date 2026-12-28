---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente de Atendimento 24h"
modulo: "Curso Completo"
aula: 3
titulo: "Contratando a VPS"
duracao: "04:46"
status: transcrita
conteudo_id: 92059
video_id: "26553737-3878-4d57-891a-9f31f8268228"
temas: []
---

# Contratando a VPS

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente de Atendimento 24h](../as10-seu-agente-de-atendimento-24h.md) › [Curso Completo](as10-m01-curso-completo.md)

← [O que é uma VPS?](../m01-curso-completo/as10-m01-a02-o-que-e-uma-vps.md) · [Acessando a VPS com SSH](../m01-curso-completo/as10-m01-a04-acessando-a-vps-com-ssh.md) →

Material: <https://drive.google.com/file/d/1zTZATywtnYWnRBWTITGxrPShYdcHG9WU/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, bem-vindos então aqui. Então, antes de mais nada, o que a gente precisa fazer? A gente precisa ter uma VPS, e o que eu recomendo é que tu utilize a Hostinger, que ela é parceira aqui da Asimov Academy, na qual ela disponibiliza para os nossos alunos um cupom de desconto. E esse cupom de desconto vai estar aqui embaixo. E aí, vamos dar esse primeiro passo, que é entrar lá na Hostinger. Eu vou entrar lá com o meu acesso, né? Acredito que tu vai ter que criar esse teu acesso na Hostinger, se tu já não tiver um. E aí, se tu já tem essa VPS, tu pode pular esse passo, mas é muito importante tu ter uma VPS dedicada para o teu agente de A, e nenhuma outra ferramenta inclusa. Por quê? Porque o agente de A, ele vai estar respondendo 24 horas por dia, ele vai estar atendendo o WhatsApp, vai estar fazendo esse processamento em simultâneo ali, algumas outras coisas, e isso pode dar qualquer tipo de interferência na hora dele responder.

**[00:51]** Então, o que eu recomendo? Agentes de A que vão estar rodando em paralelo para fazer esse atendimento, eu recomendo ir em uma VPS separada. E aí, como tu vai ver, eu tenho já aqui uma VPS contratada no meu plano. Porém, a gente vai começar aqui do zero e vamos contratar essa VPS. Então, eu vou vir aqui, né? Get VPS. Tu provavelmente, tu vai vir por aqui, né? VPS Hostinger. E aí, tu vai vir acessar por aqui, escolher o plano. Aí, eu recomendo aqui, ó, tu começa na cave M1. A cave M1, ela já consegue nos atender, mas aí, se tu não quiser ter problema nenhum, tu pode ir aqui para mais popular, que assim, ó, por muito pouca diferença, vai conseguir aqui ter o dobro, tu vai ter oito núcleos de VCPU e oito de RAM, fora também aqui, ó, o espaço em disco NVMe e a banda.

**[01:38]** Mas, se tu vai utilizar só um agente de A para esse atendimento, pode vir na cave M1. Caso contrário, tu queira criar aí inúmeros outros agentes para a tua empresa, inclusive, até revender isso, eu recomendo ali a partir do cave M4 ou cave M2. Então, eu vou, como a gente vai criar um agente de A, eu vou escolher esse aqui, o cave M1. Ele vai te levar para um check-out. Levando para o check-out, aqui, ó, ele vai perguntar se eu tenho um cupom. É aqui que vai o cupom das imóveis na qual tu vai instalar. Então, eu vou botar aqui o cupom das imóveis. E aí, aqui, ó, dependendo de momento que tu escolher, talvez tenha aqui América Latina. E aí, talvez tenha São Paulo. Eu tô vendo aqui que eu não tenho, porque alguns servidores, eles não têm a disponibilidade no Brasil. Mas, não tem problema quanto a isso. Porque tu, como tu pode ver a diferença aqui, ó, é a latência, tá?

**[02:26]** Tá aqui em volta de 170ms, e no Brasil, aqui, seria em torno de 50, 70ms. Então, é 100 milissegundos a mais que o teu agente vai ter que ter esse tempo de resposta. Então, não se preocupa quanto a isso. Então, tu pode selecionar aqui, ó, Estados Unidos, por exemplo, que é um melhor MS. Mas, se tiver América do Sul, seleciona América do Sul. Esse é o valor anual, tá? Esse é o valor aqui, anual, na verdade, ó, pra 24 meses. O que que eu vou fazer? Eu vou pegar por um mês aqui, só porque é princípio de estudo. Mas, eu recomendo, tá? Sempre peguem a VPS aí com 12 meses, ou até 24 meses, que tu vai ter mais desconto ainda em tá utilizando tua VPS. Eu vou botar um mês aqui. O backup é opcional, não faz diferença. E aqui, ó, o sistema operacional, a gente vai colocar um Ubuntu.

**[03:15]** Ubuntu, vamos botar o 2404. Aí, aqui, já vai ter atualizados os valores. Coloca aqui o cupom da Zmove. E aí, vamos continuar. Então, beleza, aqui eu já tenho o cartão de crédito. Vou dar um Submit Payment. E aí, a gente já tem a nossa VPS. Repara aqui, geralmente, quando tu vai comprar uma VPS, tu também vai ganhar um domínio. Isso é muito importante. Então, duas coisas que a gente vai precisar. A gente vai precisar da VPS e de um domínio válido. E aí, aqui, ó, eu já tenho esse domínio, que é o vitor.in.cc E aí, tu já vai vir aqui no painel e tu vai conseguir ver que a tua VPS, ela vai faltar um setup. O que eu vou fazer? Vou abrir a VPS e vou fazer o setup dela. Selecionar aqui de novo.

**[04:00]** E aí, ele já vai colocar aqui pra mim fazer um root. O que é a senha do root, tá? A senha do root, ela é nada mais, nada menos, do que tu conseguir acessar a tua VPS depois pelo teu terminal da tua máquina. Ou se tu tá usando o Windows, tu vai poder utilizar o CMD. Ou se tu tiver utilizando o Mac, como eu, tu vai poder usar o terminal ali pra acessar a tua máquina e fazer as primeiras configurações. Então, o que eu recomendo a vocês? Coloquem uma senha aí segura pra vocês estarem entrando aí na VPS de vocês. Então, por essa aula é isso, pessoal. Vocês conseguiram comprar a VPS de vocês. E aí, agora, na próxima aula, a gente vai fazer aqui um pré-setup pra ser mais rápido dessa forma. Então, eu te espero aí, pessoal, na próxima aula. E até lá.

---

← [O que é uma VPS?](../m01-curso-completo/as10-m01-a02-o-que-e-uma-vps.md) · [Acessando a VPS com SSH](../m01-curso-completo/as10-m01-a04-acessando-a-vps-com-ssh.md) →
