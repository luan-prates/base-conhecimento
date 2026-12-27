---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 4
titulo: "Main Sequence e As Zonas de Acoplamento"
duracao: "06:25"
status: transcrita
conteudo_id: 18114
video_id: "2f575225-7703-4adf-a1e9-8e6cd195f16b"
temas: []
---

# Main Sequence e As Zonas de Acoplamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Quando Acoplamento Vira Dor Arquitetural](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a03-quando-acoplamento-vira-dor-arquitetural.md) · [Entendendo Objetivos e Projeto Exemplo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a05-entendendo-objetivos-e-projeto-exemplo.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre quando o acoplamento começa a virar uma dor arquitetural. A gente viu que não basta olhar apenas se um módulo depende de muita coisa ou se muita gente depende dele. A gente também precisa entender se esse módulo é concreto demais, se ele existe uma abstração protegendo aquele ponto, se a dependência foi invertida de verdade ou se a gente só criou a interface ali que ninguém usa. Agora, eu quero dar um passo antes de mostrar isso na prática. No próximo vídeo, a gente vai abrir... um gráfico e olhar para os módulos de um projeto que eu criei, um projeto real, para que a gente tenha isso aí como exemplo. Eu vou mostrar o CA, o CE, a instabilidade, a estabilidade, a abstração, a main sequence, a zona de dor, a zona de... inutilidade, tá?

**[00:54]** E tudo isso aparecendo de uma forma bem visual, tá? Mas pra que esse gráfico ele faça mais sentido, vale a pena a gente entender primeiro a ideia por trás dele, tá? A main sequence ficou muito conhecida, tá? A partir de um dos trabalhos ali do Uncle Bob, né? O Robert C. Martin. Um cara absurdamente fantástico, já fiz mentoria, inclusive, com ele. E quando ele fala sobre estabilidade e abstração, é bem interessante. A ideia principal é tentar enxergar uma proporção saudável entre quanto um módulo é estável e quanto ele é abstrato. Pensa assim, se um módulo é muito estável, no sentido de que muita gente depende dele, ele deveria...

**[01:42]** tender a ser mais abstrato. Porque se muita gente depende daquele ponto, ele precisa ser mais fácil de evoluir, estender ou substituir, ou substituir sem quebrar o sistema inteiro. Agora, se um módulo é mais instável, ou seja, depende de muitas coisas, e ele está mais próximo, no final das contas, de detalhes de implementação. Então, ele pode ser ali mais concreto. Isso não necessariamente é um problema. Muitas vezes faz sentido com códigos mais próximos de infraestrutura, integração, formatação, ou inclusive orquestrações que sejam mais concretas. Então, o main sequence é essa linha que tenta representar uma relação saudável entre abstração e instabilidade.

**[02:30]** Só para você saber de onde isso vem, a instabilidade é calculada com uma fórmula, que é I é igual a C dividido, daí entre parênteses, CE mais CA, onde o CE é o acoplamento eferente que mostra quantas dependências saem de um módulo. O CA é o acoplamento aferente que mostra quantas dependências entram nele. Quando o resultado se aproxima de zero, o módulo tende a ser mais estável. Quando ele se aproxima de 1, ele tende a ser mais instável. Já no caso da abstração, representada ali por A, normalmente ela é calculada como a proporção de elementos abstratos em relação ao total dos elementos daquele módulo.

**[03:22]** Então, eles entram nessa conta de interfaces, classes abstratas e estruturas equivalentes. que dependendo da linguagem e da forma como a gente analisa, isso aí muda completamente a forma que foi feita. Mas o ponto é entender essa abstração. O A representa a abstração. E aí existe a ideia dessa linha ideal, que é uma forma bem simplificada, onde a gente pode ter uma formulinha que basicamente é assim. A abstração mais I é igual a 1. Então, quanto mais perto dessa relação, mais próximo o módulo... está nessa main sequence.

**[04:08]** Quanto mais distante, maior a chance dele cair em uma relação problemática. Então, não se preocupe em decorar a fórmula. O ponto aqui não é transformar isso em matemática e qualquer coisa desse tipo. Eu só estou trazendo essas contas apenas para você perceber que esse gráfico não surgiu do nada. Ele vem de uma tentativa de medir proporção entre dependência, estabilidade e abstração. E essas proporções ajudam muito. Quando a gente tem estabilidade alta e abstração alta, geralmente a gente está numa região saudável. Por exemplo, contratos centrais ou tipos bem definidos podem ser usados por muita gente sem necessidade de criador. Quando temos instabilidade alta e código concreto, isso também pode ser aceitável.

**[04:58]** Um módulo concreto que depende de muitos detalhes pode fazer sentido. dependendo do papel dele. O problema aparece nos extremos. A zona de dor aparece quando um módulo é estável, porque muita gente depende dele, mas ele é concreto demais. Ele é difícil de mudar e difícil de estender. Então aí é o caso típico de um banco de dados global ou um logger concreto que é utilizado ali por todo mundo. A zona de inutilidade... Aparece em outro extremo, que é quando a gente tem uma abstração demais, tem a necessidade de a gente ter. A gente cria interface, contrato e um monte de arquivo, mas essas abstrações acabam não protegendo nenhuma dependência.

**[05:47]** A implementação concreta continua sendo usada diretamente e isso acaba virando overengineering. Então, guarda essa ideia. Concreto demais em ponto estável gera rigidez, abstração demais sem uso gera peso. No próximo vídeo, quando a gente olhar para o gráfico do projeto, essas zonas vão ficar muito mais claras e a gente vai conseguir ver quais dos módulos estão próximos de uma proporção saudável e quais estão ali numa zona de dor e quais podem estar caminhando para uma zona de inutilidade. Beleza? Então vamos nessa para entender melhor esse gráfico.

---

← [Quando Acoplamento Vira Dor Arquitetural](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a03-quando-acoplamento-vira-dor-arquitetural.md) · [Entendendo Objetivos e Projeto Exemplo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a05-entendendo-objetivos-e-projeto-exemplo.md) →
