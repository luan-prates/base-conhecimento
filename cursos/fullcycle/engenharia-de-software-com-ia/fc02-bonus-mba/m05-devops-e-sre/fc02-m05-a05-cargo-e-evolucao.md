---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Devops e SRE"
aula: 5
titulo: "Cargo e evolução"
duracao: "06:16"
status: transcrita
conteudo_id: 15404
video_id: "418c7e5b-f503-4707-9ef8-d82feafdf124"
temas: []
---

# Cargo e evolução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Devops e SRE](fc02-m05-devops-e-sre.md)

← [Começando com DevOps](../m05-devops-e-sre/fc02-m05-a04-comecando-com-devops.md) · [SRE](../m05-devops-e-sre/fc02-m05-a06-sre.md) →

## Resumo da plataforma

### Especialização formal do papel de DevOps
A cultura DevOps, já estabelecida como base, tende a se formalizar em cargo quando o volume de deploys e mudanças deixa de caber em coordenação informal entre desenvolvimento e infraestrutura. Nesse ponto, a organização passa a precisar de pessoas dedicadas ao fluxo de entrega, com conhecimento cruzado suficiente para operar ferramentas, criar automações e sustentar a esteira. O papel deixa de ser apenas colaboração difusa e vira especialização operacional sobre o caminho que leva o software até produção.

### O perfil técnico que sustenta a esteira
Esse profissional especializado atua na fronteira entre aplicação, infraestrutura e automação. Ele entende como observar o comportamento do software, consegue lidar com setup de servidores, lê código quando necessário e cria ferramentas para reduzir atrito no processo. A função existe porque a esteira cresce em complexidade e passa a exigir alguém que enxergue o fluxo como sistema, não apenas uma etapa isolada.

### Pipeline como objeto de engenharia
Retomando o fluxo já automatizado, a esteira deixa de ser apenas build, teste e deploy e passa a ser tratada como um produto interno que precisa de manutenção, evolução e governança. Grandes organizações criam iniciativas específicas para torná-la mais fluida, previsível e reutilizável entre times. Isso muda o foco de “executar ferramentas” para “projetar e sustentar um fluxo confiável de entrega”.

### Segurança incorporada ao fluxo
A esteira madura incorpora segurança como parte do processo, e não como validação separada no fim. Isso inclui detectar bugs com impacto de segurança, exposição indevida de credenciais ou chaves de API e uso de bibliotecas vulneráveis. A motivação é simples: muitos riscos não nascem do código principal da aplicação, mas das dependências e da forma como o software é empacotado e publicado.

### SBOM
SBOM, Software Bill of Materials, é o inventário dos componentes usados pelo software, incluindo dependências, versões e licenças. Ele existe para dar visibilidade objetiva sobre o que realmente compõe a aplicação, o que permite rastrear vulnerabilidades e impactos quando uma biblioteca apresenta problema conhecido. Sem esse inventário, a equipe depende de descoberta manual para saber onde um componente vulnerável está em uso.

### Scanners de dependência e análise estática
Scanners automatizam a verificação de bibliotecas com falhas conhecidas, enquanto análise estática inspeciona o código sem executá-lo para encontrar padrões inseguros, erros recorrentes e violações de política. Essas verificações entram na esteira porque segurança e qualidade deixam de depender apenas da atenção humana durante o desenvolvimento. O efeito prático é aumentar o número de gates técnicos antes da implantação e, com isso, elevar a complexidade do pipeline.

### Benefício e custo da maturidade do fluxo
Quando a organização cria especialistas para esse fluxo e amplia a esteira com mais validações, o ganho é grande em padronização, fluidez e capacidade de entrega. Ao mesmo tempo, o processo fica mais complexo e passa a concentrar preocupação técnica em fazer o software chegar, subir e permanecer operacional. Essa maturidade resolve uma parte importante do problema, mas não encerra a questão da confiabilidade do serviço.

### Limite do foco estritamente técnico no software rodando
O foco do cargo de DevOps tende a permanecer no universo do software em execução: implantação, observação do comportamento e suporte ao funcionamento técnico da solução. Isso cobre bem a pergunta “o software sobe e roda?”, mas não responde sozinho “quanto tempo a entrega leva?”, “quanto tempo o serviço fica indisponível em incidente?” ou “como medir se a qualidade operacional está melhorando?”. Quando essas perguntas passam a importar, o fluxo precisa de uma disciplina adicional.

### Transição para SRE
A volta de sintomas como demora na esteira, incidentes recorrentes e reaparecimento da lógica de culpa mostra o limite de tratar o problema apenas como entrega técnica. A camada seguinte é SRE: uma abordagem voltada a lidar com qualidade operacional, tempo fora do ar e critérios mais objetivos para melhorar o serviço. A transição não substitui DevOps; ela surge quando fazer o software chegar e rodar já não basta para sustentar operação em escala.

## Transcrição

**[00:00]** Bom, pessoal, a gente começou a falar muito sobre a cultura de como as coisas começaram a trabalhar. Mas o que acontece? A necessidade de tanto deploy todo dia, de tanta mudança em sistema todo dia, fez com que esse processo às vezes começasse a virar um caos. Por quê? A gente precisava de ferramentas, desenvolvedores que tivessem conhecimento de infra, caras de infra que entendessem mais de desenvolvimento, e a gente começou a ter caras mais coringas. Pessoas que são especializadas cada vez mais nesse tipo de fluxo. O cara ele entende muito bem às vezes de observar a aplicação, ele entende um pouco mais de infraestrutura, o desenvolvedor consegue fazer o setup de servidores, o cara de infraestrutura consegue olhar código e ajudar a desenvolver e criar ferramentas.

**[00:56]** Então, chega num momento entre que a gente começa a ter o cargo de DevOps na empresa. Ou seja, onde as próprias empresas falam, eu preciso de pessoas dedicadas só para isso. Não adianta eu pegar um desenvolvedor ou outro cara, eu preciso de uma área, eu preciso de alguém especialista nisso. E aí, nesse momento, a gente começa a ter cargos nessa área de DevOps especializados em fazer o quê? Esses tipos de fluxo. Então, esses caras, eles conseguem entender esse fluxo, eles conseguem trabalhar com diversas ferramentas, eles criam ferramentas, as grandes empresas começam a criar iniciativas para que esse processo seja cada vez mais fluído. E, então, começa esse mundo do DevOps.

**[01:45]** A parte mais louca é que chega num momento que a gente começa a adicionar algo aqui, que é a parte de SEC também, que é a parte de segurança. Então, só para você saber que no meio dessa esteira aqui, a gente também começa a lidar um pouco mais com a parte de segurança. O que isso significa? Significa que existem diversos layers que a gente começa a perceber que o software, né, ele começa a ter problemas que são muito comuns. Bugs, esquecer código de API dentro do código, utilizar bibliotecas que tenham problemas de segurança e que não é necessariamente problema do desenvolvedor que está desenvolvendo o software em si, mas sim das dependências.

**[02:42]** Eu consegui ter uma lista bem clara, algo que normalmente a gente chama de S-BOM, com todos os detalhes de tudo que está sendo utilizado no software, licenças e tudo mais. Eu preciso de scanners, ferramentas de análise estática de código para fazer diversas verificações, então cada vez esse processo vai ficando mais complexo. O fato é que quando essa cultura é estabelecida e essas pessoas que começam a trabalhar nessa área de forma mais específica, elas começam a entender melhor esse fluxo e tudo isso acaba gerando muito, mas muito benefício para as empresas. Porém, o que acontece?

**[03:30]** Esses caras estão focados no quê? Na solução que está sendo desenvolvida. Ou seja, no universo do software ou da área que eles estão trabalhando. Então, isso aqui é um ponto importante para você entender. Esses caras, eles têm o universo do software. Então, isso aqui é um ponto importante. Eles têm o universo do software. Então isso aqui é um ponto importante, eles têm o universo do software. Então aqui eles estão pensando no software funcionar, ou seja, principalmente nos processos de implantação.

**[04:25]** Ou seja, o software é implantado, eles conseguem monitorar quando algum problema dá, ou monitorar, inclusive, esse software e entender os principais problemas. Mas o objetivo deles é um objetivo muito mais técnico aqui para a gente. Agora, o fato aqui é que chega num momento que aquela pergunta de quem é a culpa, ela começa a voltar porque muitos erros acontecem. Então, a gente começa a ver demoras em partes específicas do processo. Ou seja, uma esteira que demora quando um problema está no ar, do tempo que eu comecei a desenvolver até aquele software estar em produção, ele demora um pouco mais.

**[05:12]** Quando acontece um incidente, quanto tempo eu fiquei fora do ar? Como é que eu consigo garantir mais qualidade naquilo que eu estou fazendo para fazer com que tudo aquilo comece a melhorar. Então, a gente começa a ter outras necessidades. E essa necessidade, no final das contas, ela acaba entrando num contexto parecido com o desses DevOps, porque a parte de subir o software, garantir ali que ele está funcionando, sendo observado, ela está coberta. Mas ele é um objetivo muito técnico no aspecto de simplesmente fazer o software funcionar e ficar rodando no ar.

**[05:58]** As preocupações estão ali focadas nisso. Mas existem outras consequências quando esse fluxo não está funcionando muito bem. E aí a gente vai para um outro ponto que é chamado de SRE. E a gente vai ver isso no nosso próximo vídeo.

---

← [Começando com DevOps](../m05-devops-e-sre/fc02-m05-a04-comecando-com-devops.md) · [SRE](../m05-devops-e-sre/fc02-m05-a06-sre.md) →
