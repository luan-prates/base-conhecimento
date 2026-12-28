---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "SBOM Attestation e assinatura de imagens"
aula: 1
titulo: "Introdução ao SBOM, Attestation e assinatura de imagens"
duracao: "03:16"
status: transcrita
conteudo_id: 16624
video_id: "8cb794f9-b438-439b-bfe6-7ca709e62e9f"
temas: []
---

# Introdução ao SBOM, Attestation e assinatura de imagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [SBOM Attestation e assinatura de imagens](f405-m07-sbom-attestation-e-assinatura-de-imagens.md)

← [Conclusões sobre os recursos do Kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a10-conclusoes-sobre-os-recursos-do-kernel-do-linux.md) · [O que é SBOM](../m07-sbom-attestation-e-assinatura-de-imagens/f405-m07-a02-o-que-e-sbom.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo capítulo com três assuntos valiosos que vão permitir que nós geremos o nosso software empacotado dentro da imagem com qualidade. Nós podemos pensar na imagem como esse software empacotado ou empacotador que permite que eu pegue esse snapshot e rode na minha máquina, rode em qualquer infraestrutura, com o mínimo de ruídos possível. E é isso mesmo, a imagem foi criada para isso. Mas pensando nessa imagem, ela não seria uma espécie de caixa preta, porque tem o software, tem uma série de componentes ali dentro. Isso é muito perigoso, porque se nós não tivermos ciência do que está ali dentro, como nós podemos verificar as vulnerabilidades e ir fazendo o rastreamento dos componentes ao longo do tempo, verificando licença e várias outras informações relevantes?

**[00:54]** Então, como a imagem empacota o software, também ela pode empacotar metadados que vão nos ajudar a ter mais segurança, conformidade... e transparência do que foi empacotado ali. Então, por isso que nós vamos trabalhar com esses três assuntos, que são Westbourne, Artstation e assinatura de imagens. Todos esses três assuntos vão permitir que nós adicionemos informações no contexto da imagem, para poder fazer qualquer checagem depois ou gerar documentos que nós podemos distribuir para a nossa empresa e para os clientes, se eu estou distribuindo essa imagem para vários clientes, para que eles mesmos possam saber o que tem dentro dessa imagem, quais as vulnerabilidades que essa imagem tem, porque nenhum software é perfeito. O software que não tem vulnerabilidade é o software que não foi criado.

**[01:55]** e também garantir que essa imagem seja segura. Ela pode ter sido até modificada no intervalo de entrega para o seu servidor ou para os seus clientes. Com a assinatura, nós vamos conseguir, de fato, garantir que essa imagem que está sendo distribuída ou usada pelo servidor é a mesma que foi concebida no momento que ela foi distribuída. Então, esses assuntos aqui basicamente vão ser metadados que nós vamos lidar no contexto da imagem e permitir uma série de verificações e o legal é que o docker nos ajuda em todos esses três assuntos principalmente nesses dois primeiros aqui nós temos uma série de ferramentas e recursos para poder listar os componentes do software e colocar várias Array Stations dentro da imagem. Então, nós vamos destrinchar cada um deles. E depois, no CI, nós vamos acabar utilizando. Mais uma vez. Então, nós vamos voltar no capítulo de CI para poder fechar, vai ser o arco que nós vamos fechar como um todo, porque nós vamos gerar uma imagem com todos os conhecimentos que nós estamos adquirindo aqui durante o curso.

---

← [Conclusões sobre os recursos do Kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a10-conclusoes-sobre-os-recursos-do-kernel-do-linux.md) · [O que é SBOM](../m07-sbom-attestation-e-assinatura-de-imagens/f405-m07-a02-o-que-e-sbom.md) →
