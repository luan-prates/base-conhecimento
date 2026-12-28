---
tipo: material
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Do Zero ao Docker Hub"
aula: 11
titulo: "Quiz 3 – Docker do zero – como usar e criar containers rodando Python"
duracao: ""
status: material
conteudo_id: 82351
video_id: ""
temas: []
---

# Quiz 3 – Docker do zero – como usar e criar containers rodando Python

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Do Zero ao Docker Hub](da18-m03-do-zero-ao-docker-hub.md)

← [Upload de Imagem para Docker Hub](../m03-do-zero-ao-docker-hub/da18-m03-a10-upload-de-imagem-para-docker-hub.md) · [Teste Final – Docker do zero – como usar e criar containers rodando Python](../m03-do-zero-ao-docker-hub/da18-m03-a12-teste-final-docker-do-zero-como-usar-e-criar.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Analise o trecho abaixo e identifique o que ele demonstra: docker run -dit --name container-com-volume \ -v meu-volume:/data alpine sh -c "echo 'ola docker' > /data/teste.txt; tail -f /dev/null" docker rm -f container-com-volume docker run -dit --name container-com-volume-novo \ -v meu-volume:/data alpine tail -f /dev/null docker exec -it container-com-volume-novo cat /data/teste.txt**

- Demonstra que volumes gerenciados pelo Docker persistem os dados independentemente do ciclo de vida do container — mesmo após remover o container original, os dados continuam acessíveis ao montar o mesmo volume em um novo container.
- Demonstra que o comando docker rm -f faz backup automático dos dados do container antes de removê-lo, salvando-os no volume meu-volume.
- Demonstra que é necessário recriar manualmente os arquivos dentro do novo container, pois volumes gerenciados não preservam o conteúdo após a remoção do container original
- Demonstra que bind mounts preservam dados mesmo após a remoção do container, pois os arquivos ficam salvos no sistema de arquivos do host.

**2. No comando abaixo, qual é a função do parâmetro -v $HOME/scripts:/mnt? docker run --rm -v $HOME/scripts:/mnt python:3.13.5-bookworm /mnt/script.py**

- Mapeia o diretório $HOME/scripts do host para o diretório /mnt dentro do container via bind mount, permitindo que o script Python presente no host seja acessado e executado dentro do container.
- Copia permanentemente o arquivo script.py para dentro da imagem python:3.13.5-bookworm, tornando-o disponível em execuções futuras sem necessidade de novo mapeamento.
- Garante que o container continue ativo após a execução do script, mantendo o diretório /mnt disponível para inspeção.
- Cria um volume gerenciado pelo Docker chamado scripts e o monta no diretório /mnt do container, isolando os arquivos do host.

**3. Avalie as afirmações abaixo sobre volumes gerenciados pelo Docker e indique a alternativa que contém apenas as verdadeiras: I. Volumes gerenciados são armazenados pelo Docker em um local padrão como /var/lib/docker/volumes/, sem que o usuário precise especificar o caminho. II. Ao remover um container que utilizava um volume gerenciado, o volume e seus dados são automaticamente apagados junto com o container. III. Volumes gerenciados permitem que múltiplos containers compartilhem dados de forma simples e segura. IV. O Docker fornece mecanismos para fazer backup e restauração de volumes gerenciados utilizando comandos com tar.**

- Todas as afirmações são verdadeiras
- Apenas II e III
- Apenas I e II
- Apenas I, III e IV

**4. Qual é o principal problema que os volumes no Docker resolvem em relação ao ciclo de vida dos containers?**

- Por padrão, tudo que acontece dentro de um container é volátil — ao parar ou remover o container, seus dados desaparecem. Volumes permitem que os dados sejam salvos fora do container e persistam entre execuções.
- Volumes são necessários para que o Docker consiga baixar imagens do Docker Hub com segurança.
- Sem volumes, containers não conseguem se comunicar entre si nem com o sistema host.
- Containers não conseguem executar scripts Python sem que um volume esteja montado previamente.

**5. Analise o comando abaixo e identifique o que ele realiza: docker run --rm -v $HOME/Downloads:/mnt alpine-zero sh -c \ "curl -o /mnt/simple.txt https://sample-files.com/downloads/documents/txt/simple.txt"**

- Cria um container permanente baseado na imagem alpine-zero, monta o diretório /mnt do container no host e executa um script Python para baixar um arquivo.
- Cria um volume gerenciado pelo Docker chamado Downloads e armazena o arquivo baixado dentro do Docker, sem deixar rastros no sistema host.
- Executa o container em segundo plano, mantendo-o ativo indefinidamente enquanto faz o download do arquivo em /mnt.
- Executa um container temporário que, ao terminar, é removido automaticamente. O diretório $HOME/Downloads do host é montado em /mnt dentro do container, e o curl baixa um arquivo salvando-o diretamente no host via bind mount.

---

← [Upload de Imagem para Docker Hub](../m03-do-zero-ao-docker-hub/da18-m03-a10-upload-de-imagem-para-docker-hub.md) · [Teste Final – Docker do zero – como usar e criar containers rodando Python](../m03-do-zero-ao-docker-hub/da18-m03-a12-teste-final-docker-do-zero-como-usar-e-criar.md) →
