---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Base de segurança em containers e imagens"
aula: 10
titulo: "Conclusões sobre os recursos do Kernel do Linux"
duracao: "04:16"
status: transcrita
conteudo_id: 16652
video_id: "18eda812-e6a5-47ab-9f06-63259f33c0ad"
temas: []
---

# Conclusões sobre os recursos do Kernel do Linux

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Base de segurança em containers e imagens](f405-m06-base-de-seguranca-em-containers-e.md)

← [AppArmor e Selinux](../m06-base-de-seguranca-em-containers-e/f405-m06-a09-apparmor-e-selinux.md) · [Introdução ao SBOM, Attestation e assinatura de imagens](../m07-sbom-attestation-e-assinatura-de-imagens/f405-m07-a01-introducao-ao-sbom-attestation-e-assinatura-de.md) →

## Transcrição

**[00:00]** Nesta aula eu quero concluir todo esse material valioso que nós vimos aqui nesse curso. Nós temos que ter em mente que não existe configuração perfeita. Sempre vão ter que ter brechas, então é importante revalidar esse ambiente de tempos em tempos. Talvez seja um time de segurança da informação que vai fazer isso, talvez seja você. A questão é que nós temos que partir primeiramente do princípio do mínimo privilégio. Na verdade não é um princípio perfeito porque muitas vezes você não consegue fechar todo o ambiente Talvez não fechar todas as calls e habilitar somente as que são necessárias, porque isso pode tornar, além da identificação do que é necessário rodar no container, muito difícil. Mas eu já posso... Já tenho o Docker negando essas principais, posso negar outras, pesquisar talvez algumas que sejam prejudiciais, mas a questão é Eu tenho todo o ambiente aberto, eu só vou negar o que não é necessário. Então, mude a forma de pensar. Mas em relação ao container, usar muito bem o namespace, ter uma rede isolada para o seu container quando é necessário, evitar dele ficar acessando o hosting, ter isolamento dos PIDs, do sistema de arquivos.

**[01:19]** saber configurar o IPC, que é a configuração entre os seus processos com memória compartilhada. Tome muito cuidado quando isso for necessário. E ter sempre o usuário no root configurado. Mas containers precisam sempre ter os seus recursos limitados em termos de hardware, de disco, CPU e memória. ter filtros de syscalls e de capabilities. Isso aqui já é o básico, tá? Agora, AppArmor e CLinux já vão ser necessidades muito mais específicas e para empresas muito maiores. E obviamente é o que eu falei também na aula anterior de você entender o conceito, aí você vai praticando um pouco, pegando os exemplos que eu coloquei lá no tutorial, você vai conhecendo um pouco mais sobre isso, mas você sabe quando tem um ambiente muito complexo e diverso para poder configurar, você pode usar esses dois carinhas aqui. Se você está utilizando eles, eles já podem ser aliados e até configurar se comp e capabilities mas todos esses três podem ser usados em conjunto tá para que você tenha capabilities no primeiro nível por exemplo para evitar que você tem que ficar fazendo checagens Mais complexas, eu acho que eu até não coloquei esse material aqui dentro. Ou eu coloquei... Aqui, justamente performance e segurança. Porque capability seria um primeiro nível, então é muito rápido de fazer essa verificação. Agora, quando eu faço verificação com AppArmor e CLI, a gente está falando aqui de coisas muito rápidas, mas isso aqui demanda um pouco mais de complexidade. Então...

**[03:17]** Se você fizer uma boa mistura, quando é necessário, desses caras, você vai fazer uma boa configuração. Então, por exemplo, eu posso configurar Capabilities com o AppArmor-CLinux, permitindo que eu já verifique os privilégios do processo. Se comp, já estaria configurado aqui. seria uma boa variação também. Mas fica essa lição de todos esses pontos. O importante é que se você não conhecia isso e já está conhecendo agora, já é um grande diferencial. Tenho certeza que agora abriu a sua cabeça do que está acontecendo por trás de container, que a coisa é muito mais séria do que a gente imagina. Ele é um ambiente isolado, mas no final das contas ele compartilha o kernel do host e isso traz uma série de questões que nós temos que nos preocupar.

---

← [AppArmor e Selinux](../m06-base-de-seguranca-em-containers-e/f405-m06-a09-apparmor-e-selinux.md) · [Introdução ao SBOM, Attestation e assinatura de imagens](../m07-sbom-attestation-e-assinatura-de-imagens/f405-m07-a01-introducao-ao-sbom-attestation-e-assinatura-de.md) →
