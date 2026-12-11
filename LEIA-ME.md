# Inglês com Livros: app para Android e iPhone

Este projeto transforma o app web em um app nativo usando o Capacitor 7.
O app é o mesmo do protótipo, com duas diferenças que só funcionam no app instalado:

- **Voz do próprio celular:** a leitura em voz alta usa o motor de voz do Android/iOS (plugin `@capacitor-community/text-to-speech`). O navegador interno do Android não tem leitura em voz alta, por isso o plugin é necessário.
- **Lembrete diário:** na aba Progresso aparece a opção "Me lembrar todo dia às...", que agenda uma notificação (plugin `@capacitor/local-notifications`).
- **Treino de pronúncia:** botão "Pronúncia" na leitura e microfone no balão de cada palavra. O app ouve a frase, compara palavra por palavra e mostra a nota (plugin `@capacitor-community/speech-recognition`).
- **Botão voltar do Android:** fecha balões e janelas, volta para a tela anterior e, na Biblioteca, minimiza o app (plugin `@capacitor/app`).
- **Funciona sem internet:** as fontes (Crimson Pro, IM Fell English e Inter, via pacotes `@fontsource`) são copiadas para `www/fonts` durante a compilação.

O progresso fica salvo no próprio celular.

## Estrutura

```
www/index.html                 o app inteiro (HTML, CSS, JS, histórias e dicionário)
capacitor.config.json          nome e identificador do app
package.json                   dependências (Capacitor 7 + plugins)
assets/                        ícone e tela de abertura
.github/workflows/android.yml  gera o APK automaticamente no GitHub
```

## Opção A: gerar o APK sem instalar nada (GitHub Actions)

1. Crie uma conta no GitHub (se ainda não tiver) e um repositório novo, por exemplo `ingles-com-livros`.
2. Envie todos os arquivos deste projeto para o repositório, **incluindo a pasta `.github`**.
   - Pelo site: "Add file" > "Upload files" e arraste o conteúdo da pasta (num computador).
   - Ou pelo terminal: `git init`, `git add .`, `git commit -m "app"`, `git branch -M main`, `git remote add origin URL_DO_REPO` e `git push -u origin main`.
3. No repositório, abra a aba **Actions**. O fluxo "Gerar APK Android" começa sozinho a cada envio, ou pode ser iniciado em "Run workflow". Leva uns 5 minutos.
4. Quando terminar, o APK é publicado na página **Releases** do repositório. No celular Android, abra:
   https://github.com/brnvieira92/ingles-com-livros/releases/latest/download/ingles-com-livros.apk
5. Abra o arquivo baixado e permita "instalar apps desconhecidos" quando o Android pedir.

Todas as versões usam a mesma assinatura de teste (`ci/debug.keystore`), então uma versão nova instala por cima da anterior sem apagar o progresso. Essa chave é só para testes: para a Play Store use uma chave de verdade, guardada fora do repositório.

Se alguma etapa falhar, abra o passo com o X vermelho e copie as últimas linhas do log: com isso dá para corrigir.

## Opção B: no seu computador (Android Studio)

Requisitos: Node.js 20 ou mais novo e Android Studio (ele já instala o Java certo).

```
npm install
npx cap add android
npx cap sync android
npx cap open android
```

No Android Studio, ligue o celular com a "depuração USB" ativada e clique em Run.
Para ter notificações e voz no Android 13+, acrescente antes de `</manifest>` em `android/app/src/main/AndroidManifest.xml`:

```xml
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
<queries>
    <intent>
        <action android:name="android.intent.action.TTS_SERVICE" />
    </intent>
</queries>
```

Para gerar os ícones: `npx @capacitor/assets generate --android`.

## iPhone

Precisa de um Mac com Xcode:

```
npm install
npx cap add ios
npx cap sync ios
npx cap open ios
```

Antes, acrescente em `ios/App/App/Info.plist` as chaves `NSMicrophoneUsageDescription` e `NSSpeechRecognitionUsageDescription` (texto explicando o uso do microfone no treino de pronúncia) e copie as fontes para `www/fonts` como faz o fluxo do GitHub.

No Xcode, escolha seu Apple ID em "Signing & Capabilities" e rode no iPhone conectado.
Com uma conta Apple gratuita o app funciona por 7 dias e depois precisa ser instalado de novo; para publicar na App Store é preciso a conta de desenvolvedor paga da Apple.

## Atualizar o app

Toda mudança no app é feita em `www/index.html`. Depois de editar, envie para o GitHub (Opção A) ou rode `npx cap sync` (Opção B).

## Publicar na Google Play

O APK de teste (debug) serve para instalar no seu celular. Para a Play Store é preciso gerar um pacote assinado (AAB) e ter uma conta de desenvolvedor Google; dá para adicionar isso ao fluxo do GitHub depois.

## Meus livros (EPUB, TXT e PDF importados)

Na Biblioteca, "Importar livro" lê um arquivo do aparelho e cria um livro com toque na palavra, revisão, áudio e exercícios. O livro fica guardado só no aparelho (IndexedDB, banco `ingles-livros-db`); o progresso continua no `localStorage` como nos outros livros.

- `www/dict-en-pt.txt`: dicionário offline grande (~58 mil palavras, Wikcionário/Wiktionary, CC BY-SA 4.0), em ordem de frequência. Serve para traduzir palavras fora do `DICT` e para estimar o nível. Créditos em `www/dict-en-pt.LICENSE.txt`.
- `www/vendor/pdfjs/`: pdf.js 4.10.38 (build legacy, Apache 2.0), carregado só quando um PDF é importado.
- No app instalado e com internet, o botão Tradução traduz as frases do capítulo e palavras que nenhum dicionário conhece (tradução automática, guardada no aparelho).
- Não são aceitos: PDF escaneado (imagem), livros com DRM e formatos do Kindle (AZW, KFX, MOBI). O app explica o motivo quando recusa um arquivo.

## Versão web (iPhone e qualquer navegador)

A cada envio para a `main`, o fluxo `.github/workflows/pages.yml` publica o app no GitHub Pages:
https://brnvieira92.github.io/ingles-com-livros/

- No iPhone, abra o link no **Safari**, toque em **Compartilhar** e depois em **Adicionar à Tela de Início**. O app abre em tela cheia, funciona sem internet (service worker em `www/sw.js`) e guarda o progresso no aparelho.
- O site publica só os arquivos do app (`index.html`, `manifest.webmanifest`, `sw.js`, dicionário, ícones, leitor de PDF e fontes). Livros EPUB nunca são publicados.
- Na web, a voz e o treino de pronúncia usam os recursos do navegador e a tradução de frases usa a internet. O lembrete diário só existe no app instalado.
- Primeira vez: em **Settings > Pages**, a origem (Source) precisa estar em **GitHub Actions**.
