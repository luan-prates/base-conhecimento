---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 5
titulo: "Wavelength"
duracao: "02:34"
status: transcrita
conteudo_id: 11589
video_id: "bc184efb-0742-4edd-b2e0-13b0090e7178"
temas: []
---

# Wavelength

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Zona local](../m03-aws/f314-m03-a04-zona-local.md) · [Cadastro AWS](../m03-aws/f314-m03-a06-cadastro-aws.md) →

## Transcrição

**[00:00]** Vamos lá. Último conceito que eu quero mostrar para você aqui de distribuição regional global da AWS é o conceito de Wavelength. Esse cara é utilizado principalmente em soluções que utilizam dados móveis, como 3G, 4G, 5G, principalmente aplicações mobile. Por que isso? Porque quando a gente trabalha com dados móveis, o percurso que essa informação transita é ainda maior, porque você tem que passar pelas redes de celular, ir para a operadora para depois ir para a AWS. E aí o que acontece? O seu tempo de resposta, a sua latência é ainda maior. E existem casos onde você precisa ter uma taxa de resposta muito pequena para o usuário, para ter uma experiência melhor.

**[00:54]** E aí que entra a Wavelength. A Wavelength é quando a AWS insere uma infraestrutura direto na operadora. Então vamos dizer que eu tenho lá a TIM, Vivo, Claro, enfim, e a AWS coloca o seu hardware, a sua infraestrutura dentro da operadora. Para quê? Para que você consiga trabalhar com melhor desempenho, com uma taxa de resposta muito mais baixa, com uma latência menor. E é claro que a conexão com a AWS, com as availability zones, com as zonas locais, são muito mais rápidas da operadora em diante, porque eles têm um índice dedicado com alta velocidade. Então, se você trabalha com dispositivos móveis ou a sua aplicação vai utilizar a rede 3G, 4G, 5G, faz sentido utilizar a Wavelength.

**[01:50]** Novamente, eu não tenho ela disponível em todas as minhas regiões. Aqui, eu tenho a Wavelength aqui, eu tenho aqui na Virgínia, mas, por exemplo, no Brasil, eu aqui não tenho. Então, você tem que ver também onde tem esses recursos de distribuição regional, de infraestrutura global da AWS, beleza? Bom, legal. Então, agora, a gente entendeu o conceito da AWS de distribuição regional, ou global, mas vamos fazer agora o seguinte, vamos começar a botar a mão na massa, ter o primeiro contato com a AWS, mostrando para você como fazer o seu cadastro na AWS.

---

← [Zona local](../m03-aws/f314-m03-a04-zona-local.md) · [Cadastro AWS](../m03-aws/f314-m03-a06-cadastro-aws.md) →
