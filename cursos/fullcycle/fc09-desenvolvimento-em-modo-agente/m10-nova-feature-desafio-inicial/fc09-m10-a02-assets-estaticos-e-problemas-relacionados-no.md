---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 2
titulo: "Assets estáticos e problemas relacionados no contrato"
duracao: "04:48"
status: transcrita
conteudo_id: 17990
video_id: "a6ae813b-fbab-49a0-89ce-0107c65a1551"
temas: []
---

# Assets estáticos e problemas relacionados no contrato

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Organizando documentações](../m10-nova-feature-desafio-inicial/fc09-m10-a01-organizando-documentacoes.md) · [Geração de script de assets](../m10-nova-feature-desafio-inicial/fc09-m10-a03-geracao-de-script-de-assets.md) →

## Resumo da plataforma

### Contrato como fonte de infraestrutura de teste
O `contract.md` não descreve apenas comportamento funcional; ele também explicita a infraestrutura mínima necessária para desenvolver e validar a feature. Quando o contrato inclui `persistent state`, como usuários, tokens de sessão e vídeos já cadastrados, esses itens costumam ser simples de preparar porque são registros persistidos no banco. O problema muda de natureza quando o contrato passa a exigir arquivos reais no disco. Nesse ponto, o contrato deixa de depender só de dados estruturados e passa a depender de assets estáticos reproduzíveis.

### Static Inputs e o papel das fixtures de arquivo
`Static Inputs` são arquivos concretos exigidos pelos testes e fluxos da feature, como um MP4 válido, um arquivo com formato não suportado, um vídeo com codec inválido e um arquivo acima do limite permitido. Esses inputs existem porque certas validações só fazem sentido sobre artefatos reais: duração inspecionada por `ffprobe`, codec efetivo, extensão, estrutura do contêiner e tamanho em bytes. Retomando o cenário de upload, o contrato só é executável se esses arquivos existirem de forma previsível. Sem isso, a feature fica especificada, mas não fica testável.

### Nem todo requisito do contrato pode ser resolvido automaticamente pela IA
A IA pode ajudar a gerar alguns arquivos pequenos, como um MP4 válido usado como exemplo de upload, desde que o contrato deixe claro o que o arquivo precisa satisfazer. Isso funciona melhor quando o asset é barato de produzir e tem critérios objetivos, como formato e tamanho aproximado. A limitação aparece quando o arquivo exigido é caro, grande demais ou sensível demais para ser criado de forma ingênua. Nesses casos, depender apenas da geração automática introduz incerteza operacional.

### O caso crítico do arquivo acima de 2 GB
Um teste de limite máximo de upload exige um arquivo que realmente ultrapasse o valor configurado, por exemplo mais de 2 GB. Esse tipo de asset não deve ser commitado no repositório, porque aumenta drasticamente o custo de versionamento, clonagem e armazenamento. A solução prática é tratar o arquivo grande como artefato gerado, não como artefato versionado. O contrato continua exigindo o input, mas a equipe decide como materializá-lo durante o `test setup`.

### Gerar assets grandes por script
Quando o arquivo é grande ou inconveniente para versionar, um script de geração passa a ser a estratégia mais segura. Esse script documenta como produzir o asset necessário e permite recriá-lo sempre que o ambiente for montado, preservando reprodutibilidade sem poluir o repositório com binários pesados. No cenário do vídeo `oversized`, o script gera o arquivo localmente e o arquivo resultante fica fora do versionamento. Assim, o contrato continua atendido sem transformar o repositório em depósito de mídia.

### Git ignore e fronteira entre código e artefato
Colocar o vídeo gerado no `.gitignore` separa claramente o que é código-fonte do que é artefato temporário de teste. O script pode permanecer versionado porque ele expressa a regra de construção; o binário final não precisa permanecer no histórico. Essa distinção reduz ruído no repositório e evita commits acidentais de arquivos enormes. Também facilita a manutenção do ambiente, porque a equipe sabe exatamente o que deve ser recriado e o que deve ser compartilhado.

### Dependências externas já disponíveis não são o foco do problema
Ferramentas como `ffmpeg` e `ffprobe` entram como dependências externas do fluxo, mas aqui o ponto central não é instalá-las nem explicá-las novamente. O problema real está em fornecer inputs compatíveis com o contrato para que essas ferramentas possam validar duração, codec e estrutura do vídeo. Em outras palavras, a dependência externa só se torna útil quando os assets estáticos corretos já existem. A dificuldade prática está menos na ferramenta e mais na preparação dos arquivos certos.

### Não existe “almoço grátis” em features dependentes de arquivos reais
Features que operam sobre mídia, datasets ou outros binários sempre exigem decisões explícitas sobre origem, geração, armazenamento e versionamento dos insumos. Isso também aparece em software de IA: não é aceitável pedir que a IA crie datasets aleatórios sem critérios, porque o teste deixa de ser confiável e reproduzível. O mesmo raciocínio vale para upload de vídeo: para validar formato, codec e limite de tamanho, é obrigatório ter exemplos concretos que satisfaçam essas condições. O contrato define a necessidade; a engenharia define a estratégia operacional para cumpri-la.

## Transcrição

**[00:00]** Bom, pessoal, aqui está uma das partes aqui muito importantes, que é o seguinte, que é o nosso contract.md. Esse cara, ele vai ser usado, né, tanto para escrever a feature, para desenvolvimento, quanto para avaliação. Mas por que eu estou dizendo que esse cara aqui, nesse momento, ele é crítico? Porque a gente está fazendo um teste de uma plataforma de upload de vídeo. Para ele fazer o upload de vídeo, ele vai ter que fazer o quê? Ter vídeos para fazer uploads e testar o upload, né? E todo o contrato, ele exige uma infraestrutura ali inicial, né? Então, ele existe, ele traz aqui para a gente um persistent state aqui para a gente, que é o user Alice, com o token de sessão, um usuário de Bob, um usuário de um vídeo existente, né? Ele traz aqui diversas situações que ele vai precisar e beleza.

**[00:57]** Mas olha só que interessante, tá? Tudo isso aqui eu não estou preocupado porque são dados registros no banco de dados. Por outro lado, olha só, Static Inputs. Ele vai precisar de um vídeo de exemplo, ou seja, um MP4 válido, que vai ter aproximadamente, nesse caso aqui, 256 KB, que o FFM, o PROB vai verificar se a duração dele está ok, e vai ser usado para upload todos esses pontos aqui dessas features. Ele vai precisar de uma fixture aqui de unsupported e ele vai precisar também aqui de um oversize vídeo MP4, um arquivo que vai estar no disco materializado em um test setup que vai ser reportado com um tamanho maior que 2 gigas, que vai ser usado nesse ponto aqui, e um outro cara aqui é um vídeo com codec ruim pra fazer essa parte aqui de caso o vídeo provavelmente inválido, etc.

**[02:02]** Aqui tem as configurações, o max upload bytes e etc. Dependências externas, ffmpeg e ffprobe, eu tenho na minha máquina aqui para mim e eu não quero me preocupar com ela. Agora, nesse tipo de situação, como que a gente trabalha? Eu vou prover esse arquivo para a IA. Ela vai criar esse arquivo e por isso que não existe uma mágica por trás das coisas, tá? Se eu rodar o agente agora aqui, a gente pode fazer essa experiência, a gente pode ver o que ele vai tentar fazer. Provavelmente a IA vai conseguir e provavelmente ela vai gerar um arquivo, né? Ela vai fazer um vídeo.

**[02:49]** Eu não duvido nada de ela fazer um vídeo somente para ela conseguir trabalhar e ter esse input estático. Por outro lado, eu tenho esse teste aqui onde o vídeo tem que ter mais de 2 GB. E, obviamente, eu não vou commitar isso também no meu repositório. Então, como é que essas coisas aí ficam nesses momentos? Então, é esse tipo de coisa que a gente tem que levar em consideração. E tem várias decisões que eu posso tomar. Por exemplo, eu posso pegar um vídeo estático meu e colocar ali, ou esses vídeos pequenos ela mesma pode gerar, e esse vídeo oversized, por exemplo, eu posso ter um script que gera esse vídeo. Que vai rodar, e esse script fica, por exemplo, No meu .gitignore, quer dizer, o script não, O vídeo fica no meu .gitignore, Para garantir que isso não vá para o meu repositório.

**[03:48]** Então... Perceba, galera, que não tem almoço grátis dependendo da situação. Você tem que tomar algumas decisões dependendo da situação, Do seu tipo de software. Existem softwares, por exemplo, que eu vou trabalhar muito com software de IA, Que eu preciso de datasets. Eu não posso sair pedindo para IA sair criando aleatoriamente datasets. Eu tenho que ter esses tipos de direcionamento. O fato é que, para eu conseguir testar, para eu desenvolver uma feature de upload, Eu preciso ter exemplos de vídeo de upload. É um fato. E se eu quiser testar... Se realmente os meus limites de upload, né? O máximo de limites estão certos, Eu preciso ter os arquivos com esses limites aqui para mim, Tá? Então, como que a gente pode trabalhar em cima disso?

**[04:37]** Eu posso utilizar a própria IA para ela me ajudar a trabalhar aqui nesses aspectos, Tá? Então, a gente vai ver isso no nosso próximo vídeo.

---

← [Organizando documentações](../m10-nova-feature-desafio-inicial/fc09-m10-a01-organizando-documentacoes.md) · [Geração de script de assets](../m10-nova-feature-desafio-inicial/fc09-m10-a03-geracao-de-script-de-assets.md) →
