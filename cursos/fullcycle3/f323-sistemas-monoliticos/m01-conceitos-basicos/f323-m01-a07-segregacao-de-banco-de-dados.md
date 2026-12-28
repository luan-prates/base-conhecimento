---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Conceitos básicos"
aula: 7
titulo: "Segregação de banco de dados"
duracao: "06:28"
status: transcrita
conteudo_id: 8374
video_id: "03865769-229a-4ead-b6e5-9ff8ad6adc7a"
temas: []
---

# Segregação de banco de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Conceitos básicos](f323-m01-conceitos-basicos.md)

← [Sistemas monolíticos modulares](../m01-conceitos-basicos/f323-m01-a06-sistemas-monoliticos-modulares.md) · [E os Microsserviços](../m01-conceitos-basicos/f323-m01-a08-e-os-microsservicos.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre os sistemas monolíticos mais modulares, e agora a gente vai falar sobre um passo a frente nesses sistemas monolíticos modulares, que são os sistemas monolíticos com bancos de dados segregados. O que isso significa, galera? Que cada módulo pode ter o seu próprio banco de dados ou o seu próprio esquema. E o porquê que isso faz sentido muitas vezes? Porque uma das coisas que gera acoplamento para a gente também é o banco de dados.

**[00:49]** Eu vou dar um exemplo para vocês. Lembra que a gente falou que a gente tem aquela tabelona gigante, aquele monte de atributos para user? Vamos imaginar que por mais que eu tenha um monte de módulos, eu tenho uma única tabela de user. E é uma tabela com um trilhão de colunas, com um monte de dados. E aí de repente o Zezinho, que estava mexendo no módulo D, resolveu botar um campo, mas ele renomeou um outro e quebrou o meu módulo por conta do banco de dados. Então nesse caso, você pode pensar, considerar, fazer o que? Criar bancos de dados separados por esquema. Dessa forma você consegue realmente tudo dentro de um único sistema, mas que o acesso aos dados de cada um dos módulos sejam independentes.

**[01:44]** Uma vez que você consegue ter acesso a dados independentes, o que vai acontecer? Vai acontecer o seguinte, você vai evitar com que um sistema que tem uma carga, um módulo que tem uma carga muito grande, possa prejudicar outro que não tem uma carga tão grande assim. Você vai evitar que um módulo atrapalhe um outro, nesse exemplo, como eu falei para vocês em relação a mudar o nome de um campo. Você também consegue se sentir mais livre para conseguir trabalhar sem ter a chance de enrolar o outro desenvolvedor no outro tempo, no outro lado. Nossa Wesley, mas trabalhar com um monte de banco de dados não é um problema? Não é problema, não tem problema nenhum. Eu vou dar um exemplo, algo que é muito comum e todo mundo fala e enche o peito para falar, é sobre trabalhar com CQRS e Event Sourcing.

**[02:36]** Após você estar trabalhando com CQRS, você tem um banco para gravação, outro banco para leitura, você tem Event Sourcing, outro banco só para gravar log, então trabalhar com múltiplos bancos de dados hoje em dia já não é nenhum tabu, vamos dizer assim, no mundo do desenvolvimento. Agora o grande ponto que você tem que ter ciência aqui nesse caso é o seguinte, que você invariavelmente vai ter muito dado duplicado, ou seja, eu vou ter duas tabelas de user, provavelmente nessas tabelas de user eu vou ter o nome do cara duplicado em duas tabelas, e se alguém mudar o nome do cara, como que eu vou mudar tanto na minha quanto na do cara?

**[03:25]** Como que eu garanto, no final das contas, uma integridade nessas informações? Então perceba, de forma geral, a parada não é simples também, mudou os dados do usuário, eu tenho que provavelmente ter um evento de domínio falando, olha, o usuário mudou, esse evento vai ser replicado para um monte de gente e esse evento vai mudar e atualizar todas as bases, mas nesse momento talvez você não tenha, no final das contas, a consistência dos dados, você vai ter que correr, por exemplo, por consistência eventual, por exemplo, eu acabei de mudar o nome aqui, mas na hora que eu estou mudando aqui, nem deu tempo de replicar e o outro cara já consultou e pegou esse nome antigo, então perceba, galera, não tem bala de prata, não tem algo que simplesmente você faz e resolveu, agora eu só vou criar sistema monolítico, modular, com múltiplos bancos de dados e meus problemas estão resolvidos, não, novamente, só de adicionar módulos, você adicionou complexidade para gerenciar e fazer esse processo de gerenciamento de módulos, provavelmente essa complexidade vai se pagar ao longo prazo, porque o seu sistema, em tese, não vai ficar que nem aquele monolítico inteiramente acoplado, agora, se você começa a colocar bancos de dados embaixo desses módulos, é mais uma complexidade que vai, você vai ter que duplicar dados,

**[05:09]** se você está duplicando dados, tem problema de consistência, você quer arriscar ter uma consistência ou não, ou vamos fazer bancos de dados de uma forma parcial, por exemplo, dados base, que servem para todo mundo, vão ficar em uma única base, agora os dados especializados de cada módulo ficam separados em módulos diferentes, será que faz sentido assim? Então olha só como não existe fórmula mágica, cada sistema é um sistema, depende do arquiteto, do dev em si, pensar como que isso vai ser organizado, o grande ponto e o que eu quero nesse momento aqui, é que você consiga abrir um pouco a sua mente e principalmente perceber a quantidade de opções que a gente pode ter para trabalhar com sistemas monolíticos e evitar aquela complexidade gigante que a gente tem em relação a microserviços.

**[06:10]** Então eu acho que essa que é a grande pegada que eu queria trazer aqui para vocês, legal? E a gente vai seguindo no curso porque tem bastante coisa para a gente ver, inclusive em relação a conceitos aqui também. Um grande abraço e até o nosso próximo vídeo.

---

← [Sistemas monolíticos modulares](../m01-conceitos-basicos/f323-m01-a06-sistemas-monoliticos-modulares.md) · [E os Microsserviços](../m01-conceitos-basicos/f323-m01-a08-e-os-microsservicos.md) →
