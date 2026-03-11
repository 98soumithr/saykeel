# Popular Punjabi Language Repositories — Comprehensive Research

A curated list of the most popular and important open-source repositories for the Punjabi language ecosystem, covering NLP, machine translation, OCR, speech, datasets, and cultural/religious tools.

---

## 1. NLP & Language Models

### 1.1 goru001/nlp-for-punjabi
- **URL:** https://github.com/goru001/nlp-for-punjabi
- **What it does:** Contains state-of-the-art language models and classifiers specifically for Punjabi. Includes ULMFiT and TransformerXL models trained on Punjabi Wikipedia articles and news datasets. Achieves 97.12% classification accuracy on Punjabi news articles.
- **Why it's important:** This is the most dedicated, Punjabi-specific NLP repository on GitHub. It serves as the backbone for Punjabi support in the iNLTK toolkit. For anyone building Punjabi text classification, text generation, or embeddings, this is the go-to starting point.

### 1.2 goru001/inltk (iNLTK — Natural Language Toolkit for Indic Languages)
- **URL:** https://github.com/goru001/inltk
- **Stars:** 600+
- **Downloads:** 40,000+
- **What it does:** Provides out-of-the-box support for data augmentation, textual similarity, sentence embeddings, word embeddings, tokenization, and text generation in 13 Indic languages including Punjabi (`pa`). Published at EMNLP-2020's NLP-OSS workshop.
- **Why it's important:** This is the easiest way for developers to add Punjabi NLP capabilities to their applications. A simple `setup('pa')` call gives you access to pre-trained models for multiple tasks. It dramatically lowers the barrier to entry for Punjabi language processing.

### 1.3 anoopkunchukuttan/indic_nlp_library
- **URL:** https://github.com/anoopkunchukuttan/indic_nlp_library
- **License:** MIT
- **What it does:** Python library for common text processing and NLP tasks across Indian languages. Supports Gurmukhi (Punjabi) for text normalization, transliteration between scripts, tokenization, and script detection.
- **Why it's important:** Handles the fundamental building blocks of Punjabi text processing — normalizing quirky Unicode behavior in Gurmukhi script, converting between scripts, and tokenizing text. Essential preprocessing for any downstream Punjabi NLP pipeline.

### 1.4 AI4Bharat/IndicBERT (v1 and v2)
- **URL (v1):** https://github.com/AI4Bharat/Indic-BERT-v1
- **URL (v2):** https://github.com/AI4Bharat/IndicBERT
- **HuggingFace:** https://huggingface.co/ai4bharat/indic-bert
- **License:** MIT
- **What it does:** A multilingual ALBERT-based model pre-trained on 12 Indian languages including Punjabi, using a corpus of ~9 billion tokens (IndicCorp with 20.9B tokens for v2). Has 10x fewer parameters than comparable multilingual models while achieving on-par or better performance.
- **Why it's important:** Provides powerful contextual embeddings for Punjabi that can be fine-tuned for tasks like sentiment analysis, named entity recognition, question answering, and text classification. Its small size makes it practical for deployment even on resource-constrained systems.

### 1.5 iknoorjobs/punjabi-nltk
- **URL:** https://github.com/iknoorjobs/punjabi-nltk
- **What it does:** A Natural Language Toolkit built specifically for Gurmukhi Punjabi, providing NLTK-style utilities tailored to the language.
- **Why it's important:** While iNLTK covers many Indic languages, this is a dedicated NLTK-style library focused exclusively on Punjabi, offering more specialized processing for Gurmukhi text.

### 1.6 L3Cube Punjabi-BERT (HuggingFace)
- **HuggingFace:** https://huggingface.co/l3cube-pune
- **What it does:** A monolingual BERT model trained exclusively on Punjabi data, showing improvements over multilingual models like MuRIL and IndicBERT on certain downstream tasks.
- **Why it's important:** The only monolingual BERT model dedicated solely to Punjabi. Monolingual models often outperform multilingual ones on language-specific tasks because they don't dilute capacity across dozens of languages.

---

## 2. Machine Translation

### 2.1 AI4Bharat/IndicTrans2
- **URL:** https://github.com/AI4Bharat/IndicTrans2
- **What it does:** The first open-source transformer-based multilingual NMT (Neural Machine Translation) model supporting all 22 scheduled Indian languages including Punjabi. Supports 110 translation directions. Open-sources training data (BPCC), back-translation data, models, evaluation benchmarks (IN22), and all scripts.
- **Why it's important:** This is the gold standard for Punjabi machine translation. It enables high-quality translation between Punjabi and English, as well as between Punjabi and other Indian languages. The 2025 RoPE-based variants handle sequences up to 2048 tokens.

### 2.2 AI4Bharat/indicTrans (v1)
- **URL:** https://github.com/AI4Bharat/indicTrans
- **What it does:** The predecessor to IndicTrans2, supporting machine translation for 11 Indic languages including Punjabi.
- **Why it's important:** While superseded by v2, this was a pioneering effort in open-source Indic machine translation and still serves as a reference implementation.

### 2.3 GokulNC/Indic-PersoArabic-Script-Converter
- **URL:** https://github.com/GokulNC/Indic-PersoArabic-Script-Converter
- **What it does:** Supports transliteration between Gurmukhi and Shahmukhi scripts for Punjabi, as well as Hindi-Urdu conversion.
- **Why it's important:** Punjabi is unique in being written in two completely different scripts — Gurmukhi (used in India) and Shahmukhi (used in Pakistan). This tool bridges the script divide, enabling content to be accessible to Punjabi speakers on both sides of the border.

---

## 3. OCR (Optical Character Recognition)

### 3.1 tesseract-ocr/tessdata (Gurmukhi trained data)
- **URL:** https://github.com/tesseract-ocr/tessdata/blob/main/script/Gurmukhi.traineddata
- **What it does:** Pre-trained LSTM models for Gurmukhi script OCR as part of the Tesseract OCR engine — the most widely used open-source OCR system in the world.
- **Why it's important:** Enables digitization of printed Punjabi text from books, documents, signs, and historical manuscripts. Critical for preserving and making searchable the vast body of printed Punjabi literature.

### 3.2 JaidedAI/EasyOCR
- **URL:** https://github.com/JaidedAI/EasyOCR
- **What it does:** Ready-to-use OCR supporting 80+ languages and all major scripts including Punjabi (Gurmukhi). Built on PyTorch.
- **Why it's important:** One of the most popular modern OCR libraries. Provides Punjabi OCR accessible to millions of developers through a simple API call.

### 3.3 indic-ocr (GitHub Organization)
- **URL:** https://github.com/indic-ocr
- **What it does:** Open-source project building OCR tools specifically for Indian languages. Hosts Tesseract trained models optimized for Indian languages including Punjabi (language code: `pan`).
- **Why it's important:** Provides Tesseract OCR models specifically tuned and optimized for Punjabi/Gurmukhi, often outperforming the generic Tesseract models.

### 3.4 jmdvinodjmd/HCR-Net
- **URL:** https://github.com/jmdvinodjmd/HCR-Net
- **What it does:** Deep learning-based script-independent handwritten character recognition supporting Gurmukhi/Punjabi among 14+ scripts. Uses VGG16 transfer learning, reducing parameters by 34%. Establishes 26 benchmark results.
- **Why it's important:** Handwritten Gurmukhi recognition is far more challenging than printed OCR. This is one of the few tools that tackles handwritten Punjabi character recognition, essential for digitizing handwritten manuscripts, letters, and historical documents.

---

## 4. Speech (TTS & ASR)

### 4.1 gurmukh-tatras/punjabi_speech_to_text_data
- **URL:** https://github.com/gurmukh-tatras/punjabi_speech_to_text_data
- **What it does:** Open-source training data for building Automatic Speech Recognition (ASR) models for Punjabi.
- **Why it's important:** Data is the biggest bottleneck for Punjabi speech technology. This repository provides the labeled audio data needed to train speech-to-text models, which is extremely valuable for a language that is under-resourced in the speech domain.

### 4.2 ai4bharat/indic-parler-tts (HuggingFace)
- **URL:** https://huggingface.co/ai4bharat/indic-parler-tts
- **What it does:** Text-to-speech model supporting 18 Indian languages including Punjabi. Offers precise control over background noise, reverberation, expressivity, pitch, and speaking rate.
- **Why it's important:** Enables Punjabi voice assistants, audiobook generation, accessibility tools for visually impaired Punjabi speakers, and voice-enabled applications in the Punjabi language.

### 4.3 AI4Bharat/IndicVoices
- **URL:** https://github.com/AI4Bharat/IndicVoices
- **What it does:** A massive dataset of 12,000 hours of natural/spontaneous speech (read 8%, extempore 76%, conversational 15%) from 22,563 speakers covering 22 languages including Punjabi. Used to build IndicASR, the first ASR model supporting all 22 scheduled Indian languages.
- **Why it's important:** The largest open-source speech dataset covering Punjabi. The variety of speech types (read, extempore, conversational) makes it invaluable for training robust, real-world Punjabi speech recognition.

### 4.4 AI4Bharat/IndicVoices-R
- **URL:** https://github.com/AI4Bharat/IndicVoices-R
- **What it does:** The largest multilingual Indian TTS dataset — 1,704 hours from 10,496 speakers across 22 languages. Accepted at NeurIPS 2024 (Datasets and Benchmark Track).
- **Why it's important:** Premier open-source TTS training data for Punjabi, enabling high-quality voice synthesis.

### 4.5 AI4Bharat/IndicF5
- **URL:** https://github.com/AI4Bharat/IndicF5
- **What it does:** Near-human quality polyglot TTS model trained on 1,417 hours of high-quality speech supporting 11 Indian languages including Punjabi.
- **Why it's important:** State-of-the-art open-source TTS model for Punjabi (2025). Produces near-human quality Punjabi speech output.

### 4.6 AI4Bharat/IndicWav2Vec
- **URL:** https://github.com/AI4Bharat/IndicWav2Vec
- **License:** MIT
- **What it does:** Multilingual pre-trained Wav2Vec 2.0 models for 40 Indian languages. Includes pretraining, fine-tuning, and evaluation scripts.
- **Why it's important:** Foundation model for building Punjabi speech recognition systems. Self-supervised pretraining means it can learn from unlabeled Punjabi audio, which is abundant compared to labeled data.

### 4.7 Open-Speech-EkStep/vakyansh-models
- **URL:** https://github.com/Open-Speech-EkStep/vakyansh-models
- **What it does:** Production-ready speech-to-text models for Indic Languages. Includes a Punjabi model (`punjabi_large_ssl_500`) trained on 500 hours using Conformer SSL. TTS models use Glow TTS + HiFi GAN.
- **Why it's important:** One of the most production-ready Punjabi ASR solutions available, with both speech-to-text and text-to-speech capabilities from the EkStep Foundation.

### 4.8 synesthesiam/opentts
- **URL:** https://github.com/synesthesiam/opentts
- **What it does:** Open Text-to-Speech server that unifies multiple open-source TTS systems. Includes Punjabi as a supported voice.
- **Why it's important:** Provides a server-based architecture for deploying Punjabi TTS in production applications, home automation systems, and accessibility tools.

### 4.9 harmindersinghnijjar/streamlit-punjabi-ai
- **URL:** https://github.com/harmindersinghnijjar/streamlit-punjabi-ai
- **What it does:** Punjabi AI chatbot combining ChatGPT with translation and Punjabi TTS using Narakeet's API. Converts speech to Gurmukhi text and translates to English.
- **Why it's important:** End-to-end demonstration of a Punjabi AI assistant with both speech input and output capabilities.

---

## 5. Datasets & Corpora

### 5.1 AI4Bharat/indicnlp_corpus
- **URL:** https://github.com/AI4Bharat/indicnlp_corpus
- **License:** CC BY-NC-SA 4.0
- **What it does:** A large-scale, general-domain corpus for Indian languages containing 2.7 billion words across 10 languages including Punjabi. Collected from news articles, Wikipedia, and web crawls.
- **Why it's important:** Large text corpora are the foundation of modern NLP. This dataset is essential for pre-training language models, building word embeddings, and training any statistical or neural model for Punjabi language understanding.

### 5.2 AI4Bharat/indicnlp_catalog
- **URL:** https://github.com/AI4Bharat/indicnlp_catalog
- **What it does:** A collaborative, community-curated catalog of all available NLP resources for Indic languages, including datasets, models, tools, and research papers relevant to Punjabi.
- **Why it's important:** Serves as the definitive directory for finding Punjabi NLP resources. Saves researchers and developers hours of searching by aggregating links to corpora, pretrained models, evaluation benchmarks, and tools in one place.

### 5.3 ssokhey/english-punjabi-corpus
- **URL:** https://github.com/ssokhey/english-punjabi-corpus
- **What it does:** English-Punjabi parallel corpus from a master's project on Neural Machine Translation. Includes a pretrained model.
- **Why it's important:** One of the few dedicated English-Punjabi parallel corpora on GitHub, essential for training translation models.

### 5.4 AI4Bharat/Indic-Glossaries
- **URL:** https://github.com/AI4Bharat/Indic-Glossaries
- **What it does:** Collection of glossary datasets for Indian languages. The English-Punjabi glossary contains 152,081 entries across domains (general, legal, education, healthcare, automobile, news).
- **Why it's important:** The largest open-source English-Punjabi glossary. Domain-specific glossaries are critical for accurate technical translation.

### 5.5 GurjotSinghMahi/punjabi_news_website_crawlers
- **URL:** https://github.com/GurjotSinghMahi/punjabi_news_website_crawlers
- **What it does:** Python crawlers for building Punjabi news corpus from punjabitribuneonline.com, punjabijagran.com, and jagbani.punjabkesari.in. Has extracted 134,000+ articles, 6M+ word tokens, and 500K+ sentences in 9 news genres. Backed by peer-reviewed research.
- **Why it's important:** A practical tool for building large-scale Punjabi text corpora from news sources. The resulting corpus is useful for training language models, building news classifiers, and studying Punjabi media.

### 5.6 Kartikaggarwal98/Indian_ParallelCorpus
- **URL:** https://github.com/Kartikaggarwal98/Indian_ParallelCorpus
- **What it does:** Curated list of publicly available parallel corpus for Indian languages including Punjabi. References CVIT-IIITH PIB and Mann ki Baat corpora.
- **Why it's important:** Aggregator of parallel corpora resources for Punjabi machine translation research.

### 5.7 Open-Speech-EkStep/ULCA-asr-dataset-corpus
- **URL:** https://github.com/Open-Speech-EkStep/ULCA-asr-dataset-corpus
- **What it does:** Includes Punjabi SME Dataset (11 hours) covering education and news domains.
- **Why it's important:** Curated Punjabi speech dataset specifically for ASR training.

### 5.8 tangentscraps/punjabi
- **URL:** https://github.com/tangentscraps/punjabi
- **What it does:** A Punjabi word database / dictionary resource.
- **Why it's important:** Useful as a lexical resource for spell checkers, word games, educational apps, and as a seed dictionary for NLP tools that need a vocabulary of valid Punjabi words.

---

## 6. Gurmukhi Script & Sikh/Gurbani Tools

### 6.1 shabados/gurmukhi-utils
- **URL:** https://github.com/shabados/gurmukhi-utils
- **Stars:** 36
- **What it does:** JavaScript utilities library for converting, analyzing, and testing Gurmukhi strings. Supports conversion between Unicode, ASCII, English, Spanish, Punjabi, Hindi, and Devanagari representations.
- **Why it's important:** Gurmukhi text processing in JavaScript is essential for web applications serving the Punjabi community. This library handles the complex encoding and transliteration challenges that make Gurmukhi web development difficult.

### 6.2 shabados/database (Shabad OS Database)
- **URL:** https://github.com/ShabadOS/database
- **Stars:** 49
- **What it does:** A digital representation of Sikh Bani and other Panthic texts with a public logbook of community-sourced corrections. Receives ~6,400 weekly npm downloads.
- **Why it's important:** This is the most comprehensive open-source digital Gurbani database. It's used by Gurdwaras worldwide for projecting Bani, by developers building Sikh apps, and by researchers studying Gurbani. The community correction model ensures ongoing accuracy.

### 6.3 shabados/presenter
- **URL:** https://github.com/shabados/presenter
- **What it does:** Desktop application for displaying Gurbani on projectors, TVs, tablets, and live streams at Gurdwaras and homes. Uses a server-client model allowing multiple controllers and displays.
- **Why it's important:** Modernizes how Gurbani is presented in Sikh worship. Used by Gurdwaras globally to display Bani text during services, replacing older proprietary systems with an open-source alternative.

### 6.4 shabados/SantLipi
- **URL:** https://github.com/shabados/SantLipi
- **What it does:** A Unicode font for Gurmukhi with custom glyphs and ligatures designed to faithfully represent all Gurmukhi in the Shabad OS Database.
- **Why it's important:** Standard Unicode fonts often fail to render historical Gurmukhi ligatures and special characters found in Gurbani. SantLipi fills this gap, ensuring accurate visual representation of sacred texts.

### 6.5 KhalisFoundation (GitHub Organization)
- **URL:** https://github.com/KhalisFoundation
- **Key repos:** sttm-web, sttm-desktop (SikhiToTheMax), banidb-api, anvaad-js
- **What it does:** Maintains SikhiToTheMax (the most popular Gurbani search tool), BaniDB API ("the most accurate Gurbani database ever"), and Anvaad-JS transliteration toolkit for Gurmukhi ASCII to Unicode conversion.
- **Why it's important:** A major organization powering the Gurmukhi/Gurbani software ecosystem. SikhiToTheMax is used in Gurdwaras and homes worldwide.

### 6.6 KhalisFoundation/anvaad-js
- **URL:** https://github.com/KhalisFoundation/anvaad-js
- **What it does:** JavaScript transliteration toolkit for Gurmukhi ASCII to Unicode, romanized, and other character sets. Available on npm.
- **Why it's important:** Essential tool for Gurbani/Sikh scripture applications needing Gurmukhi transliteration in JavaScript.

### 6.7 GurbaniNow (GitHub Organization)
- **URL:** https://github.com/GurbaniNow
- **What it does:** Gurbani search engine with repositories for database, fonts, and hukamnama archive (daily readings from Sri Darbar Sahib, Amritsar).
- **Why it's important:** Provides Gurbani search and daily scripture access used by the global Sikh community.

### 6.8 gurbaninow/gurmukhi-fonts
- **URL:** https://github.com/gurbaninow/gurmukhi-fonts
- **What it does:** GurbaniAkhar-compatible and Unicode Gurmukhi Fonts with various fixes. Available in OTF, WOFF2, TTF formats.
- **Why it's important:** Standard Gurmukhi fonts used across Gurbani applications and Punjabi websites.

### 6.9 shabados/mobile
- **URL:** https://github.com/shabados/mobile
- **What it does:** Android and iOS app for searching, navigating, and presenting the Shabad OS database.
- **Why it's important:** Mobile access to the Gurmukhi scripture database for the global Sikh community.

### 6.10 irvanjitsingh/discovergurbani
- **URL:** https://github.com/irvanjitsingh/discovergurbani
- **What it does:** Android app for searching Sikh Scriptures. Supports 52 languages, 13 transliterations, and audio recitation.
- **Why it's important:** One of the most multilingual Gurbani access apps available.

### 6.11 Nanakshahi Calendar Library
- **Stars:** 16
- **What it does:** JavaScript library to compute Nanakshahi calendar dates and Gurpurabs (Sikh holidays).
- **Why it's important:** The Nanakshahi calendar is the official Sikh calendar. This library enables apps and websites to display correct Sikh dates and holiday information programmatically.

---

## 7. Spell Checking & Text Tools

### 7.1 ashudeep/punjabi-spell-checker
- **URL:** https://github.com/ashudeep/punjabi-spell-checker
- **What it does:** A spell checker for Punjabi language written in Python. Uses a dictionary of ~150,000 Punjabi words and minimum edit distance for generating correction suggestions.
- **Why it's important:** Spell checking is a fundamental tool for any language's digital ecosystem. This is one of the few open-source spell checkers specifically built for Punjabi, addressing challenges unique to Gurmukhi script like similar-looking character pairs.

---

## 8. Transliteration

### 8.1 AI4Bharat/IndicXlit
- **URL:** https://github.com/AI4Bharat/IndicXlit
- **What it does:** A transformer-based multilingual transliteration model (11M parameters) supporting Roman-to-native-script conversion and vice versa for 21 Indic languages including Punjabi. Trained on Aksharantar dataset (26M word pairs).
- **Why it's important:** Millions of Punjabi speakers type in Roman script on their phones and computers. IndicXlit converts this romanized Punjabi into proper Gurmukhi script, which is critical for social media, messaging apps, and search engines to understand Punjabi content typed in Roman letters.

### 8.2 KSubedi/transliteration-input-tools
- **URL:** https://github.com/KSubedi/transliteration-input-tools
- **What it does:** Unofficial client to Google's Transliteration Backend supporting multiple languages including Punjabi (`pa`).
- **Why it's important:** Provides easy access to Google's transliteration API for Punjabi input.

---

## 9. POS Tagging, NER & Morphological Analysis

### 9.1 avineshpvs/indic_tagger
- **URL:** https://github.com/avineshpvs/indic_tagger
- **What it does:** Indian Language Tagger and Chunker for Hindi, Telugu, Tamil, Marathi, Punjabi, Kannada, Malayalam, Urdu, and Bengali. Supports POS, chunk, parse, and NER with CRF, HMM, and LSTM models. Includes pre-trained CRF models for Punjabi.
- **Why it's important:** The primary open-source POS tagger and NER tool with Punjabi support. Part-of-speech tagging and named entity recognition are foundational NLP tasks needed for information extraction, question answering, and text understanding.

### 9.2 libindic/indicstemmer
- **URL:** https://github.com/libindic/indicstemmer
- **What it does:** Rule-based stemmer for Indian languages including a merged Punjabi stemmer contribution.
- **Why it's important:** Stemming reduces words to their root form, improving search recall and text classification accuracy for Punjabi.

### 9.3 faisaltareque/Multilingual-Sentence-Tokenizer
- **URL:** https://github.com/faisaltareque/Multilingual-Sentence-Tokenizer
- **What it does:** Sentence tokenizer and stemmer supporting 40+ languages including Punjabi (ISO code `pa`).
- **Why it's important:** Quick multilingual tokenization solution for Punjabi text processing pipelines.

---

## 10. Keyboard & Input Tools

### 10.1 smc/Indic-Keyboard
- **URL:** https://github.com/smc/Indic-Keyboard
- **License:** Apache 2.0
- **What it does:** Privacy-aware versatile keyboard for Android supporting 23 languages and 60 layouts. Includes Punjabi keyboard with Phonetic, Inscript, and Transliteration layouts.
- **Why it's important:** The most comprehensive open-source Punjabi keyboard for Android. Privacy-aware design means no keylogging or data collection, unlike many commercial keyboards.

### 10.2 ratreya/lipika-ime
- **URL:** https://github.com/ratreya/lipika-ime
- **What it does:** Multi-codepoint, user-configurable phonetic input method engine for Mac OS X with built-in support for all Indic languages including Punjabi.
- **Why it's important:** Open-source Punjabi input method for macOS, filling a gap where most Punjabi keyboard tools are only available for Windows and Android.

---

## 11. Gurmukhi Fonts

### 11.1 typeoff/dasa
- **URL:** https://github.com/typeoff/dasa
- **What it does:** Libre handwriting font supporting Gurmukhi and Latin scripts with discretionary ligatures and oldstyle figures.
- **Why it's important:** Beautiful open-source Gurmukhi handwriting font for design and publishing.

### 11.2 typeoff/moga
- **URL:** https://github.com/typeoff/moga
- **What it does:** Handwriting font covering Gurmukhi and Latin scripts, named after Moga city in Punjab.
- **Why it's important:** Additional open-source Gurmukhi handwriting font option for creative applications.

---

## 12. Learning & Education

### 12.1 amardeep0/learnPunjabi
- **URL:** https://github.com/amardeep0/learnPunjabi
- **What it does:** Curated learning resources — 200 videos covering Punjabi alphabets, Matra, vocabulary, grammar, poems, stories, and application writings. Links to resources from Research Centre for Punjabi Language Technology, Punjabi University Patiala.
- **Why it's important:** A one-stop hub for Punjabi language learners with structured educational content.

### 12.2 JasrajB29/Punjabi-English-Dictionary-UPDATED
- **URL:** https://github.com/JasrajB29/Punjabi-English-Dictionary-UPDATED
- **What it does:** Punjabi-English dictionary MVP using a relational database, with plans for crowdsourcing to scale.
- **Why it's important:** Open-source bilingual dictionary for Punjabi learners and translators.

### 12.3 flarum-lang/punjabi
- **URL:** https://github.com/flarum-lang/punjabi
- **What it does:** Punjabi Language Pack for the Flarum forum software.
- **Why it's important:** Localization of web platforms into Punjabi helps create online spaces where Punjabi speakers can interact in their native language.

---

## 13. Curated Resource Lists

### 13.1 vanangamudi/awesome-resources-for-indic-nlp
- **URL:** https://github.com/vanangamudi/awesome-resources-for-indic-nlp
- **What it does:** Aggregated list of NLP resources for Indian languages. Tracks Punjabi NLP progress including language model perplexity (~13) and classification accuracy (~89%).
- **Why it's important:** The best curated list for discovering Punjabi NLP resources quickly.

---

## 14. Utility Tools

### 14.1 google/corpuscrawler
- **URL:** https://github.com/google/corpuscrawler
- **What it does:** Google's tool for building linguistic corpora from web pages. Can target Punjabi-language websites.
- **Why it's important:** General-purpose tool for building Punjabi text corpora at scale from the open web.

### 14.2 CogComp/wikidump-preprocessing
- **URL:** https://github.com/CogComp/wikidump-preprocessing
- **What it does:** Script for processing Wikipedia dumps in any language. Use language code `pa` for Punjabi.
- **Why it's important:** Enables processing Punjabi Wikipedia into usable NLP corpora — a foundational data source for Punjabi language models.

---

## 15. Major Frameworks with Punjabi Support

These are large, well-established projects that include Punjabi among their supported languages:

| Framework | Punjabi Feature | URL |
|-----------|----------------|-----|
| **Stanford Stanza** (7,700+ stars) | Tokenization, POS tagging, NER, parsing | https://github.com/stanfordnlp |
| **spaCy** | Multilingual NLP pipeline | https://github.com/explosion/spaCy |
| **HuggingFace Transformers** | Pre-trained models, fine-tuning | https://github.com/huggingface/transformers |
| **NVIDIA NeMo** | ASR and TTS training | https://github.com/NVIDIA/NeMo |
| **eSpeak** | Text-to-speech synthesis | https://github.com/espeak-ng/espeak-ng |

---

## Summary Table

| Category | Top Repository | Why It Matters |
|----------|---------------|----------------|
| NLP Models | goru001/nlp-for-punjabi | Best Punjabi-specific language models |
| NLP Toolkit | goru001/inltk | Easiest way to add Punjabi NLP to apps |
| Text Processing | anoopkunchukuttan/indic_nlp_library | Core text preprocessing for Gurmukhi |
| BERT Models | AI4Bharat/IndicBERT | Contextual embeddings for Punjabi |
| Translation | AI4Bharat/IndicTrans2 | Gold standard for Punjabi translation |
| OCR | tesseract-ocr/tessdata | Digitize printed Gurmukhi text |
| Handwriting OCR | jmdvinodjmd/HCR-Net | Handwritten Gurmukhi recognition |
| Speech Dataset | AI4Bharat/IndicVoices | 12,000 hrs speech across 22 languages |
| TTS Model | AI4Bharat/IndicF5 | Near-human Punjabi speech synthesis |
| ASR Model | Open-Speech-EkStep/vakyansh-models | Production-ready Punjabi STT |
| Corpus | AI4Bharat/indicnlp_corpus | Large-scale Punjabi training data |
| Parallel Corpus | ssokhey/english-punjabi-corpus | EN-PA translation training data |
| Glossary | AI4Bharat/Indic-Glossaries | 152K English-Punjabi glossary entries |
| News Crawler | GurjotSinghMahi/punjabi_news_website_crawlers | Build Punjabi corpora from news |
| Script Tools | shabados/gurmukhi-utils | Gurmukhi string processing in JS |
| Gurbani DB | ShabadOS/database | Digital Gurbani for apps & Gurdwaras |
| Gurbani Search | KhalisFoundation/sttm-web | SikhiToTheMax — most popular Gurbani search |
| POS Tagger | avineshpvs/indic_tagger | POS tagging & NER for Punjabi |
| Spell Check | ashudeep/punjabi-spell-checker | Punjabi spelling correction |
| Transliteration | AI4Bharat/IndicXlit | Roman to Gurmukhi conversion |
| Script Conversion | GokulNC/Indic-PersoArabic-Script-Converter | Gurmukhi ↔ Shahmukhi |
| Keyboard | smc/Indic-Keyboard | Open-source Punjabi keyboard for Android |
| Fonts | shabados/SantLipi | Advanced Gurmukhi Unicode font |
| Learning | amardeep0/learnPunjabi | Punjabi language learning resources |

---

## Key Organizations

| Organization | Focus | URL |
|-------------|-------|-----|
| **AI4Bharat (IIT Madras)** | Translation, BERT, Speech, TTS, Corpora, Glossaries | https://github.com/AI4Bharat |
| **ShabadOS** | Gurmukhi utilities, Gurbani database, fonts | https://github.com/ShabadOS |
| **KhalisFoundation** | SikhiToTheMax, BaniDB, transliteration | https://github.com/KhalisFoundation |
| **GurbaniNow** | Gurbani search, fonts, hukamnama | https://github.com/GurbaniNow |
| **Open-Speech-EkStep** | Production ASR/TTS models | https://github.com/Open-Speech-EkStep |
| **goru001 (Gaurav Arora)** | iNLTK, nlp-for-punjabi | https://github.com/goru001 |
| **indic-ocr** | OCR models for Indian scripts | https://github.com/indic-ocr |

---

*Total repositories cataloged: 50+*
*Research compiled on March 11, 2026*
