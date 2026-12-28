---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Decisões na escolha do API Gateway"
aula: 2
titulo: "Desenho equipes"
duracao: "07:35"
status: transcrita
conteudo_id: 8401
video_id: "ccbf4827-cabe-4841-be47-87c71b7164e6"
temas: []
---

# Desenho equipes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Decisões na escolha do API Gateway](f307-m04-decisoes-na-escolha-do-api-gateway.md)

← [Características não funcionais](../m04-decisoes-na-escolha-do-api-gateway/f307-m04-a01-caracteristicas-nao-funcionais.md) · [Monitoramento](../m05-observabilidade/f307-m05-a01-monitoramento.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente falou um pouco das características não funcionais com o API Gateway para você utilizar na escolha do modelo deployment do API Gateway e agora a gente vai falar um pouco das equipes. E porque é importante considerar o desenho das equipes da sua companhia na escolha do API Gateway. O primeiro é sempre como referência o livro Tito Pollard, que fala um pouco sobre esses times. Mas aqui, por exemplo, se a sua empresa tem uma estrutura via time de API Gateway, cujo time é responsável sempre pelo deployment das APIs, pela padronização de APIs e por qualquer atividade relacionada a APIs. Você tem um time único e central, ele que aprova os OpenMPIs, ele que aprova como fazer o deployment de API, ele que atua no API Gateway para fazer o deployment da API. Então, você tem um time de API.

**[01:03]** Em geral, companhias que tem esse time de API, elas tendem a ter esse desenho aqui. Você tem torres de especialidades, por exemplo, torre de UI, torre de Media, torre de DB e torre de, por exemplo, API. Então, que seriam os processos expertos aqui, o time de API. Então, nesse caso, quando você tem uma empresa segmentada por especialidades, que é a lei de Conway aqui, em geral aplicada, é recomendado que você tenha menos instâncias e menos deployment de API Gateway. Por que? Porque se você imagina um time de API, num contexto grande, com um grande número de equipes e grande número de serviços, ele tem que controlar tanto o API Gateway de borda, quanto os internos.

**[01:56]** Muito provavelmente, se você tiver muitas instâncias para esse time tomar conta, fica um pouco difícil desse time atuar em todos esses API Gateway, porque, de novo, é um único time. Todos os outros times demandam esse time. Então, ter muitas instâncias de API Gateway para esse time pode ficar um pouco complexo para ele gerenciar. Tem que falar em manter a plataforma rodando, olhando métricas e tudo mais. Então, nesse modelo de empresa que você tem torres, o desenho mais sugerido pode ser esse desenho aqui, onde você só aplica um Kong API Gateway no edge da sua infraestrutura, que ele só atuaria ali com os consumidores. Esse Kong aqui, você não teria, porque, de novo, complica demais o gerenciamento por um time só. E, muito provavelmente, esse time de APIs aqui, que são os times de processos, vai ficar com gargalo. Pode ser que sua API não é para ser deployada, pode ser que o seu contrato não seja validado no tempo hábil, porque, de novo, esse time tem demandas, tem as suas prioridades. Então, nesse caso, quanto menos instâncias de API Gateway tiver, é melhor e mais saudável fica o ambiente. Lembrando que você só utiliza o Kong como edge. Isso é importante.

**[03:29]** Por outro lado, se sua empresa tem um desenho com a manobra inversa de Kong, que os times são segregados por tipo de negócio e você tem várias especialidades dentro do time, é bem legal que você, talvez, utilize demais autonomias para esse time e que esse time, via pipeline de automação, consiga configurar essas instâncias internas de Kong API Gateway e que esse time possa ficar responsável por essa instância de API Gateway que protege os serviços dele. Então, perceba que aqui, na verdade, a gente distribuiu.

**[04:14]** A gente tinha um time de API que era responsável por tudo e agora a gente tem um time que tem especialistas de API que são capazes de atuar nesses Kongs aqui e atuar em termos de monitoramento e atuar em termos de deployment, configurar deployment de API nesses Kongs internos. Então, na verdade, você distribuiu essa responsabilidade entre os times e daí nesse modelo, muito provavelmente, esse tipo de deployment seja mais agradável para você porque o time vai ser responsável pelo Kong API Gateway e pelas configurações e você potencialmente não vai ter mais gargalo como você tinha no time de API. Lembrando que, nesse caso, que você decide distribuir as configurações para os times e você tem especialistas de API nos times, é importante que você tenha um pipeline e uma plataforma. Então, por isso que esse livro aqui fala muito sobre criar times de plataforma e você viabilize o deployment das APIs nesse Kong API Gateway da forma mais automatizada possível, porque daí você consegue aplicar alguns padrões, aplicar algumas regras geral para a companhia e, ainda assim, distribuir a responsabilidade. Esse é o melhor cenário porque a gente consegue fazer o deployment da API de maneira bastante padronizada e bastante distribuída e ninguém se torna gargalo. Então, por isso que é importante você entender como as suas equipes funcionam dentro da empresa, como que é o contexto de utilização de times dentro da sua empresa, para que você escolha uma maneira mais adequada de

**[05:55]** API Gateway. Então, só recapitulando, se você tem um time de API, muito provavelmente esse tipo de deployment somente de Edge vai te ajudar porque o time de API Gateway vai trabalhar nesse deployment externo. Você tem um deployment, em geral, esses times, essas empresas têm uma única instância de API Gateway, um API Gateway um pouco mais robusto ali na ponta, com deployments maiores. O time de API trabalharia nesse contexto aqui. Quando você tem, você faz a manobra inversa de Cogwin, você tem times com responsabilidades e multidisciplinares, você pode lançar a mão de usar uma API Gateway de Edge e usar uma API Gateway interna, mas que o time seja capaz de configurar esse Cogwin API Gateway interno, para ele proteger o contexto dele, via automação, em geral, você consegue um bom resultado.

**[06:50]** Então, sempre que você for escolher o modelo de deployment do API Gateway, leve em consideração o time, entenda as necessidades, como a gente falou no vídeo anterior, as necessidades do deployment do API Gateway, veja se você tem um time de infraestrutura que trabalha com isso, vê se está confortável. Então, são vários pontos que você tem que levar em consideração para escolher o seu API Gateway e leve em consideração para que você tenha uma adoção de API Gateway de uma maneira mais simples e mais uniformizada possível, para que você consiga evoluir a plataforma. Beleza pessoal? Então é isso, no próximo vídeo a gente vai falar um pouco de como você faz para dar os próximos passos de utilização do API Gateway. Então, até lá!

---

← [Características não funcionais](../m04-decisoes-na-escolha-do-api-gateway/f307-m04-a01-caracteristicas-nao-funcionais.md) · [Monitoramento](../m05-observabilidade/f307-m05-a01-monitoramento.md) →
