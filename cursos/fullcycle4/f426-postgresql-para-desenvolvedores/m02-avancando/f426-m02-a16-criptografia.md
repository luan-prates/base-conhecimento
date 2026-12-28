---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 16
titulo: "Criptografia"
duracao: "03:02"
status: transcrita
conteudo_id: 18702
video_id: "3bb3740b-5318-42c7-bd04-c9616fb8c733"
temas: []
---

# Criptografia

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Segurança](../m02-avancando/f426-m02-a15-seguranca.md) · [Hands On 6](../m02-avancando/f426-m02-a17-hands-on-6.md) →

## Transcrição

**[00:00]** Então vamos lá, uma passada mais rápida aqui sobre dois tipos de criptografia que a gente tem que são importantes de serem configuradas também. Primeiro a criptografia em trânsito, SSL e TLS. Ela protege a comunicação entre a aplicação e o banco de dados. Se a sua aplicação e o banco estão em redes diferentes, por exemplo, o tráfego pode ser interceptado, né? E aí o man-in-the-middle ali pega os dados abertos e consegue expor isso. Então, é muito importante sempre você usar SSL, TLS e TLS ou TLS em produção, principalmente, para garantir a segurança em trânsito, né? Nessas consultas, como eu falei, entre redes.

**[00:53]** A criptografia em trânsito é configurada do lado do servidor e também do lado do driver de aplicação. Então é bom sempre estar atento às configurações tanto do servidor quanto da aplicação e não deixar de usar a criptografia em trânsito para evitar dados interceptados entre redes da sua aplicação e banco de dados. E o segundo tipo de criptografia que a gente vai falar, também rapidinho, é a criptografia em repouso. A criptografia em repouso protege os dados no disco em si, né? A forma mais comum é a nível do sistema operacional. Então, para dados extremamente sensíveis, você pode usar algo além disso, né? Por exemplo, o PDCrypto, ele criptografa colunas específicas. Então, vamos lá. Você tem uma criptografia em disco, do próprio SQL e aí tem alguma coluna que o dado não pode de maneira alguma ser vazado, lido de maneira alguma, então você pode usar essa extensão para fazer isso especificamente uma coluna ter uma criptografia maior, mas o que é importante de deixar aqui na mesa também, criptografia em coluna tem um custo de performance, quando você precisar fazer alguma operação nessa coluna, você vai ter maior latência do que se ela não tivesse, claro, nenhum outro, nenhum tipo de criptografia aplicada em cima dela, tá? Então, sempre utilizar a criptografia de trânsito, né?

**[02:33]** Criptografia em trânsito e também criptografia em repouso. Não é boa prática a gente deixar os dados abertos e... sem nenhum tipo de controle de criptografia, de segurança em cima deles, certo? Beleza, vamos fazer então uma demonstração prática aqui desse princípio de maior privilégio, vamos falar rapidinho sobre o erro de acesso que o usuário pode tomar, tá? Vamos falar disso então no próximo vídeo.

---

← [Segurança](../m02-avancando/f426-m02-a15-seguranca.md) · [Hands On 6](../m02-avancando/f426-m02-a17-hands-on-6.md) →
