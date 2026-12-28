---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Devops e SRE"
aula: 3
titulo: "Resolução"
duracao: "06:40"
status: transcrita
conteudo_id: 15402
video_id: "e3a3ea6c-2f9a-44e3-a55b-8345ddccfb0d"
temas: []
---

# Resolução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Devops e SRE](fc02-m05-devops-e-sre.md)

← [Contexto e antagonismo](../m05-devops-e-sre/fc02-m05-a02-contexto-e-antagonismo.md) · [Começando com DevOps](../m05-devops-e-sre/fc02-m05-a04-comecando-com-devops.md) →

## Resumo da plataforma

### Gap técnico entre código e ambiente
O incidente demora a ser resolvido quando o conhecimento necessário está dividido entre duas áreas que enxergam apenas partes diferentes do sistema. Desenvolvimento entende o código, o comportamento da aplicação e as mudanças recentes; infraestrutura entende servidor, banco, configuração, scripts e procedimentos operacionais. Quando a falha depende da combinação desses elementos, nenhuma das áreas consegue diagnosticar sozinha com velocidade. Esse gap técnico transforma a recuperação em um processo de alinhamento entre especialistas, e não em uma resposta direta ao problema.

### Resolução de incidente em silos
Conforme visto anteriormente, os silos criam fronteiras de responsabilidade; no incidente, isso aparece como dependência mútua para descobrir a causa. Infraestrutura tende a suspeitar de mudança no software porque não enxerga a lógica interna da aplicação, enquanto desenvolvimento tende a suspeitar de banco, servidor ou configuração porque não domina o ambiente operacional. O resultado é um ciclo de tentativa, validação e descarte de hipóteses até que os dois lados consigam montar o quadro completo. Quando trabalham juntos, a resolução acelera, mas ainda assim o processo é reativo e custoso.

### Efeito cascata entre bug, configuração, logs e checklist
Nem todo incidente nasce de uma causa única; muitas falhas aparecem como efeito cascata entre uma mudança pequena no código e uma condição específica do ambiente. Um bug pode depender de uma configuração particular de produção, não gerar log útil e também não estar coberto pela checklist operacional. Nesse cenário, cada área enxerga apenas um sintoma parcial, o que dificulta localizar a origem real do problema. A consequência prática é que o incidente parece “inexplicável” até que código e ambiente sejam analisados em conjunto.

### Operação centrada em receber um artefato
Em muitos contextos tradicionais, a operação recebia um artefato pronto, como um arquivo JAR, e sua responsabilidade prática era subir esse pacote e executar o deploy. Esse modelo presume que o comportamento da aplicação já vem suficientemente fechado dentro do artefato e que o ambiente apenas precisa hospedá-lo corretamente. O problema é que aplicações reais dependem de configurações, integrações, variáveis de ambiente e condições de execução que não ficam totalmente visíveis nesse repasse. Quando a operação atua apenas como publicadora do artefato, perde capacidade de diagnosticar falhas que emergem da interação entre software e infraestrutura.

### Tempo de recuperação e impacto no negócio
O custo do incidente não está apenas na existência da falha, mas no tempo necessário para restaurar o serviço. Quanto maior o período fora do ar, maior o impacto financeiro, maior a insatisfação do cliente e maior a pressão sobre a empresa. Esse tempo cresce quando a investigação depende de coordenação manual entre áreas separadas e de conhecimento disperso. Reduzir o tempo de recuperação exige encurtar o caminho entre detectar, entender e corrigir a falha.

### Frequência de deploy como fator de inviabilidade operacional
O modelo antigo ainda funcionava, com dificuldade, quando os deploys aconteciam uma vez por mês, por trimestre ou por semestre. Mesmo assim, cada publicação já exigia preparação especial e concentrava risco em um “dia do deploy”. Quando a frequência sobe para dezenas, centenas ou milhares de deploys, o processo manual deixa de ser apenas lento e passa a ser inviável. A escala operacional muda o problema de patamar: não basta esforço humano adicional, porque o próprio modelo de trabalho não comporta esse volume.

### Escala operacional e necessidade de mudança de modelo
Retomando a tensão entre mudança contínua e estabilidade, a escala expõe por que a operação manual não sustenta sistemas modernos. Scripts isolados e automações pontuais ajudam, mas não resolvem um fluxo em que a responsabilidade continua fragmentada e a recuperação depende de articulação tardia entre equipes. Quando organizações chegam a milhares de deploys por dia, a operação precisa ser pensada como engenharia de fluxo e confiabilidade, não como execução manual de etapas. É nesse ponto que DevOps e, depois, SRE deixam de ser apenas ideias organizacionais e passam a responder a uma necessidade operacional concreta.

## Transcrição

**[00:00]** Bom pessoal, seguinte no vídeo anterior a gente estava contando a história e o panorama geral quando a gente estava falando do mundo, como que o mundo era há algum tempo atrás, e na realidade esse mundo ainda existe mas ele tende a mudar ou deixar de existir ao longo do tempo, então é o seguinte, a gente chegou no momento de, de quem é a culpa? O momento crítico, as pessoas discordando, né? E quando eu falo brigando, tá? O antagonismo eu não tô falando do lado pejorativo, o pessoal saia na porrada e ficava xingando um outro. Às vezes acontecia, mas na real, o ponto é que são objetivos diferentes.

**[00:45]** Mas, pega um momento que o problema tem que ser resolvido. Então, a gente precisa resolver o incidente. Então, nesse momento, aconteciam algumas coisas bem claras. A primeira coisa é que a galera de infraestrutura não entende do software de forma geral. Normalmente eles têm alguns scripts, algumas documentações, algumas checklists para eles verificarem quando tiver algum problema. Mas no final das contas, ele não entende do software. Então, ele realmente também, muitas vezes, tende a dizer que deve ser algo que mudou no software e que eu não consigo ver e nesse momento eu preciso de desenvolvedor.

**[01:42]** eu preciso de desenvolvedor. E quando a gente chama esse desenvolvedor em conjunto com o cara de infraestrutura, o desenvolvedor fala, eu não entendo de infra. Talvez possa ser o banco de dados, pode ser servidor, configuração e etc. Então, tem um gap de conhecimento muito grande entre essas duas áreas. Então, nesse momento, esses caras batem cabeça, sentam juntos e aí até conseguir chegar na solução. Então, eles resolvem esse problema e daí, nessa hora, vai ter uma discussão, obviamente, no bom sentido, pra sentar junto, entender, e quando essas duas coisas acabam se juntando, normalmente o problema é resolvido mais rapidamente, independente de qual área.

**[02:48]** O grande ponto é que se a gente perceber nos dias de hoje, às vezes o problema que acontece num software, o problema não necessariamente era um bug do desenvolvedor ou uma forma errada de como a pessoa operou o software. Às vezes acontece que nem um efeito cascata. Às vezes o problema realmente é dos dois. Uma configuração, uma mudança que o desenvolvedor fez que gerou um pequeno bug e esse bug não era visto em produção, não estava na checklist do cara de infraestrutura, ali para ele não trazia nenhum log, não trazia nada, e aí de repente o que acontecia, o cara de infra, também ele não tinha essa capacidade de entender configurações, etc. Muitas vezes o que ele tinha é um arquivo jar do Java, que ele subia, fazia o deploy e daí a coisa era para estar funcionando.

**[03:40]** Então eles resolviam esse incidente falando, ah, o problema estava nessa configuração e essa configuração não conseguiu ajustar no servidor e alguma coisa desse tipo. Então, o que acontecia, eles resolviam esse incidente em conjunto. O problema é que o tempo de falha nesse momento, o tempo onde o sistema ficou fora do ar, ele acabava sendo muito grande. E aí, nesse caso, acabava gerando problemas de grana, problemas de clientes bravos, e assim por diante, acabava afetando a empresa. O ponto aqui é, como que eu consigo melhorar esse processo e assim por diante, acabava afetando a empresa. O ponto aqui é, como que eu consigo melhorar esse processo, fazer com que isso acontecesse de forma mais rápida, mais fluida e também de uma forma que quando a gente tiver erro, nós conseguíssemos fazer essa recuperação desse incidente de uma forma mais rápida, tá?

**[04:48]** E eu tenho uma observação muito importante aqui pra vocês, pessoal, que era o seguinte, nessa época, né, era deploy uma vez por mês, uma vez por mês. Trimestre, semestre. Ou seja, o deploy não acontecia na maioria das vezes diariamente. Era toda uma preparação para o famoso dia do deploy que as coisas iriam acontecer. Então, isso acontecia e já tinha todo esse problema quando um deploy às vezes acontecia. Agora, imagina nos dias de hoje, onde a dinâmica e a tecnologia é ainda mais utilizada do que antigamente, onde acontecem muitos e muitos deploys.

**[05:42]** Então, se você olha, mercado livre é 10, 15, 20 mil deploys ali por dia. Como é possível uma área de infraestrutura conseguir fazer tanto esse ciclo, que normalmente, inclusive, era até manual, óbvio, sempre teve scripts e ferramentas que automatizavam, mas conseguir dar vazão para isso era quase que impossível. Mas chegou um dia que isso acabou virando insustentável. Então, vamos para a outra parte do nosso vídeo, onde eu vou falar, trazer a ideia do DevOps para você entender realmente, de de verdade o que é o DevOps e depois em seguida o que a gente faz a gente traz alguns exemplos e depois a gente vai pra outro momento que é o famoso momento do SRE, fechou?

**[06:38]** então vamos nessa

---

← [Contexto e antagonismo](../m05-devops-e-sre/fc02-m05-a02-contexto-e-antagonismo.md) · [Começando com DevOps](../m05-devops-e-sre/fc02-m05-a04-comecando-com-devops.md) →
