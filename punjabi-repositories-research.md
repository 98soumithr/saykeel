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
- **What it does:** A multilingual ALBERT-based model pre-trained on 12 Indian languages including Punjabi, using a corpus of ~9 billion tokens. Has 10x fewer parameters than comparable multilingual models while achieving on-par or better performance.
- **Why it's important:** Provides powerful contextual embeddings for Punjabi that can be fine-tuned for tasks like sentiment analysis, named entity recognition, question answering, and text classification. Its small size makes it practical for deployment even on resource-constrained systems.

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
- **What it does:** Ready-to-use OCR supporting 80+ languages and all major scripts. Has an open issue/request for Gurmukhi script support. Built on PyTorch.
- **Why it's important:** EasyOCR is one of the most popular modern OCR libraries. Adding full Gurmukhi support here would make Punjabi OCR accessible to millions of developers through a simple API call.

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

### 4.3 synesthesiam/opentts
- **URL:** https://github.com/synesthesiam/opentts
- **What it does:** Open Text-to-Speech server that unifies multiple open-source TTS systems. Includes Punjabi as a supported voice.
- **Why it's important:** Provides a server-based architecture for deploying Punjabi TTS in production applications, home automation systems, and accessibility tools.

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

### 5.3 tangentscraps/punjabi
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

### 6.5 Nanakshahi Calendar Library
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
- **What it does:** A transformer-based multilingual transliteration model (11M parameters) supporting Roman-to-native-script conversion and vice versa for 21 Indic languages including Punjabi.
- **Why it's important:** Millions of Punjabi speakers type in Roman script on their phones and computers. IndicXlit converts this romanized Punjabi into proper Gurmukhi script, which is critical for social media, messaging apps, and search engines to understand Punjabi content typed in Roman letters.

---

## 9. Sentiment Analysis & Classification

### 9.1 Devanagari Sentiment Analysis
- **What it does:** Analyzes sentiments in Hindi, Marathi, Punjabi, and Gujarati text data. Preprocesses text, trains ML models, and visualizes sentiment with word clouds and scores.
- **Why it's important:** Sentiment analysis for Punjabi enables businesses, governments, and researchers to understand public opinion from Punjabi social media, news, and reviews — a capability that barely existed before these tools.

---

## 10. Punjabi AI & Chatbots

### 10.1 Punjabi AI / ChatGPT Integration
- **What it does:** A Punjabi AI chatbot with translation capabilities and Punjabi text-to-speech using Narakeet's API.
- **Why it's important:** Demonstrates practical integration of modern AI (ChatGPT) with Punjabi language capabilities, making conversational AI accessible to Punjabi speakers.

---

## 11. Major Frameworks with Punjabi Support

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
| Speech Data | gurmukh-tatras/punjabi_speech_to_text_data | Train Punjabi ASR models |
| TTS | ai4bharat/indic-parler-tts | Generate Punjabi speech |
| Corpus | AI4Bharat/indicnlp_corpus | Large-scale Punjabi training data |
| Script Tools | shabados/gurmukhi-utils | Gurmukhi string processing in JS |
| Gurbani | ShabadOS/database | Digital Gurbani for apps & Gurdwaras |
| Spell Check | ashudeep/punjabi-spell-checker | Punjabi spelling correction |
| Transliteration | AI4Bharat/IndicXlit | Roman to Gurmukhi conversion |
| Script Conversion | GokulNC/Indic-PersoArabic-Script-Converter | Gurmukhi ↔ Shahmukhi |

---

*Research compiled on March 11, 2026*
