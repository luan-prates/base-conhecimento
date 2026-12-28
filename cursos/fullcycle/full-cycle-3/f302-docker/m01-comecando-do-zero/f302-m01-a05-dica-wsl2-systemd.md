---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Começando do zero"
aula: 5
titulo: "Dica WSL2 + systemd"
duracao: ""
status: material
conteudo_id: 12239
video_id: ""
temas: []
---

# Dica WSL2 + systemd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Começando do zero](f302-m01-comecando-do-zero.md)

← [Instalando WSL 2 do zero](../m01-comecando-do-zero/f302-m01-a04-instalando-wsl-2-do-zero.md) · [Backup com WSL 2](../m01-comecando-do-zero/f302-m01-a06-backup-com-wsl-2.md) →

## Conteúdo

Olá Pessoal.

Um ponto importante quando trabalhamos com WSL2 + systemd, precisamos ajustar o arquivo wsl.conf e deixar apenas o systemd=true definido, pois o Docker já está sendo iniciado automaticamente como um processo pelo próprio systemd.

Para realizar a configuração, vamos acessar o arquivo wsl.conf:

Terminal WSL2 (Linux)

Execute o comando: sudo vim /etc/wsl.conf

Entre em modo de edição apertando a tecla “ i “ no teclado.

O arquivo deve ter a seguinte configuração:

[boot]

systemd=true

Para salvar e sair, faça o seguinte passo:

tecla ESC, “ : ” wq - (wq = write, quit ou escreva / partir)

Agora acesse um terminal Windows PowerShell e rode o comando wsl –shutdown, para reiniciar o WSL2 (Linux).

Bons estudos.

---

← [Instalando WSL 2 do zero](../m01-comecando-do-zero/f302-m01-a04-instalando-wsl-2-do-zero.md) · [Backup com WSL 2](../m01-comecando-do-zero/f302-m01-a06-backup-com-wsl-2.md) →
