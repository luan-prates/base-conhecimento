---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 1
titulo: "Instruções gerais"
duracao: "02:19"
status: transcrita
conteudo_id: 9640
video_id: "2b9476eb-3a5e-4fad-b5ef-1bc6f3825f83"
temas: []
---

# Instruções gerais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [C4-Microservices](../m07-c4-model/f324-m07-a10-c4-microservices.md) · [Criando entidade Client](../m08-microsservico-walletcore/f324-m08-a02-criando-entidade-client.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente colocar a mão na massa e nós vamos iniciar pelo nosso microserviço Core, a nossa Wallet Core, e o porquê que eu estou dizendo isso? Porque essa Wallet vai ser a responsável por receber e realizar as transações, ela também vai poder cadastrar clientes e também novas contas. Então esse microserviço já tem, de forma geral, bastante responsabilidade, porém, como o nosso sistema é bem pequeno, a gente consegue trabalhar com essas responsabilidades num único sistema. E para a gente desenvolver esse microserviço, a gente poderia estar utilizando qualquer linguagem de programação, mas para esse microserviço em específico, a gente vai utilizar a linguagem Go, que vai ser basicamente muito tranquilo para você ver como é que a gente vai desenvolver, beleza?

**[01:03]** Então o que eu estou partindo no momento aqui? Que você já tenha instalado a linguagem Go no seu computador. Wesley, como que eu faço isso Wesley? Vai no site go.dev, baixa, instala, tem até executável para você instalar, quando você for no seu Visual Studio Code, você digita aqui Go e você instala esse pacote, essa extensão principal da linguagem Go. Você fazendo isso, e daí você vai dar um Command Shift P, se digita Go e dá um Install Update Tools e seleciona tudo, dá um OK e já era, você está com o Go rolando aí bonitão no seu computador.

**[01:52]** Maravilha? Pessoal, no próximo vídeo a gente vai começar a trabalhar, criar estruturas de pastas, a gente vai começar os nossos primeiros passos para a gente fazer esse microserviço de uma forma mais rápida possível, de uma forma mais compacta possível, porque o nosso objetivo aqui não é ficar lapidando o sistema, é entender como que os sistemas se comunicam utilizando os microserviços, beleza? Então vamos nessa, até o nosso próximo vídeo.

---

← [C4-Microservices](../m07-c4-model/f324-m07-a10-c4-microservices.md) · [Criando entidade Client](../m08-microsservico-walletcore/f324-m08-a02-criando-entidade-client.md) →
