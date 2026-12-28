---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Observabilidade"
aula: 4
titulo: "Configurando o Logstash"
duracao: "03:46"
status: transcrita
conteudo_id: 11319
video_id: "db56782a-7de8-4f43-9149-aebc962c9894"
temas: []
---

# Configurando o Logstash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Observabilidade](f336-m24-observabilidade.md)

← [Adicionando Kibana ao docker compose](../m24-observabilidade/f336-m24-a03-adicionando-kibana-ao-docker-compose.md) · [Configurando o Filebeats](../m24-observabilidade/f336-m24-a05-configurando-o-filebeats.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E agora nós iremos definir o último container dentro desse Docker Compose. Nós ainda também precisamos adicionar a definição do container do Filebits dentro do outro Docker Compose, que é o Docker Compose da aplicação. Porém aqui, para esse Docker Compose específico, será o último. Vamos lá, assim como eu fiz para os outros dois containers, eu vou copiar toda a definição do container e vou colar aqui dentro. Vamos lá, logstash, beleza. A imagem ela vem de docker.elastic.co barra logstash e nós temos a versão sendo 7.17.10, a mesma das demais. Temos a definição de um container name aqui, sem segredo. Temos a mesma política de reinicialização, então em caso de falha o container ele reinicia automaticamente. E temos o mapeamento de volume, nós estamos mapeando para dentro de .docker, barra logstash, barra pipeline. Aqui é o diretório dentro do container para o qual nós estamos mapeando esse volume e estamos dizendo que é um mapeamento read-only. Nós temos também um mapeamento de portas, um mapeamento padrão para a porta 25826 e a mesma porta para dentro do container. E a porta 5044 também sendo mapeada para a porta 5044 de dentro do container. E por fim, uma variável de ambiente aqui, que é uma configuração aqui de full, dessa variável de ambiente, nós não precisamos entrar em detalhes do significado aqui dessa variável de ambiente, beleza?

**[01:29]** Vamos salvar esse arquivo e para o logstash nós precisamos de algumas configurações adicionais, uma vez que ele precisa saber de onde estão vindo os dados, que no nosso caso os dados virão do filebits, né, virão do bits. Nós precisamos também saber se há algum filtro que nós precisamos aplicar sobre esses logs, se há alguma transformação, como adição de alguma tag, remoção de alguma tag, alguma transformação qualquer nesses elementos que nós precisamos efetuar e também qualquer output para onde nós vamos enviar todos esses logs. Bom, nós vamos precisar aqui, pessoal, criar esse diretório, esse diretório que nós estamos mapeando. Então, nós vamos aqui para dentro de elastic.docker, vamos definir uma nova pasta e nós, dentro aqui da pasta pipeline, nós vamos criar o arquivo logstash.conf. Pessoal, esse arquivo de configuração, ele possui três componentes principais, um input, um filter e, por fim, um output. Bom, os nomes são bem explicativos, né?

**[02:29]** Aqui em input, nós vamos colocar de onde estão vindo os dados que o logstash precisa fazer a ingestão e esses dados, eles vêm do bits e aqui nós precisamos informar a porta pela qual esses dados serão enviados, que é a porta 5044, que inclusive está mapeada aqui, 5044. E, por fim, nós vamos definir aqui o output. O output, ele será o elasticsearch, nós vamos definir aqui elasticsearch e nós precisamos passar os hosts, que no nosso caso é somente um, nós estamos trabalhando aqui com single node e esse elasticsearch, ele está definido no host elasticsearch, porta 9200. Pessoal, nós não vamos definir nenhum filtro aqui, nós não temos essa necessidade, porém, qualquer transformação, qualquer condição que nós quiséssemos adicionar aqui para a ingestão desses dados, nós poderíamos aplicar aqui em filter e também colocar diversas transformações nesses logs, tá bom? Porém, por enquanto, nós podemos deixar isso em branco, porque nós não temos a necessidade de fazer essa transformação.

**[03:34]** Vamos salvar o arquivo e, beleza, pessoal, dentro desse docker-compose aqui, do nosso arquivo elastic, nós já temos todos os containers definidos. Na próxima aula, nós trabalharemos com o Filebits. Espero vocês lá!

---

← [Adicionando Kibana ao docker compose](../m24-observabilidade/f336-m24-a03-adicionando-kibana-ao-docker-compose.md) · [Configurando o Filebeats](../m24-observabilidade/f336-m24-a05-configurando-o-filebeats.md) →
