## Recommended project name

**MorphoCheck**

### Repository name

`morphocheck`

### Short description

A pedagogical English morphological segmentation tool that distinguishes database-derived analyses from human-reviewed Modern English morphology.

### GitHub About description

**A teaching-oriented English morphology tool for exploring word segmentation, roots, affixes, and morphological structure using MorphoLex-based analyses and human review.**

### README opening

**MorphoCheck** is a pilot tool for exploring the morphological structure of English words. It was initially developed as a teaching resource for morphology courses and uses existing morphological database information as a starting point for analysis.

The project aims to make morphological segmentation easier to interpret by presenting information such as:

* morphological segmentation
* roots and affixes
* number of morphemes
* part of speech
* free and bound roots
* synchronic Modern English analysis
* alternative or etymological analyses where relevant
* human-reviewed teaching recommendations
* supporting linguistic references

A key principle of MorphoCheck is to distinguish between **database-derived segmentation** and **recommended synchronic analyses for Modern English**. Existing lexical resources may analyse words at different levels of morphological or etymological depth. MorphoCheck therefore preserves the original database analysis while allowing a separate human-reviewed interpretation for teaching and research purposes.

### Current status

**Pilot / Work in Progress**

The current version uses a stratified pilot sample from **MorphoLex-en**, selected according to morphological complexity and part of speech. Database segmentations are parsed into more readable structural representations and are being manually reviewed before inclusion in the curated dataset.

### Current pipeline

`MorphoLex-en → cleaning → segmentation parsing → structural representation → stratified sampling → human review → MorphoCheck interface`

### Long-term direction

The project may later expand into:

* a larger curated English morphological segmentation dataset
* an openly documented annotation framework
* comparison of database, expert, and LLM morphological analyses
* a pedagogical tool for teaching English morphology
* research on synchronic versus etymological morphological segmentation
