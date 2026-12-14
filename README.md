# packedjoyo

A collection of various data related to *Jōyō Kanji (常用漢字)* packed into a single structured archive file. The purpose of this repository is to provide a single structured source of various data relating to the matter.

This archive file contains Jōyō Kanji list, example words with reading and meaning, and GIF/static image files corresponding to each kanji.

## Usage

To generate this archive file, first download the required datasets by typing this in your terminal and pressing enter:

```
python scripts/download.py
```

Then to actually generate the file:

```
python scripts/generate.py
```

### Archive Structure

```
data.json
kanji/
  gif/
    一.gif
    二.gif
    ...
  static/
    一.png
    二.png
    ...
```

As for `data.json`, look at the example data for understanding the structure:

```json
{
    "kanji_characters": [
        {
            "kanji": "亜",
            "jis_x_0213": "1-16-01",
            "jis_gl": "3021",
            "euc_jis_2004": "B0A1",
            "shift_jis_2004": "889F",
            "unicode": "U+4E9C"
        },
        ...
    ],
    "kanji_examples": [
        {
            "word":"ＡＢＣ順",
            "kanji": ["順"],
            "readings": ["エービーシーじゅん"],
            "meanings": [
                ["alphabetical order"]
                // Each inner list represents a separate JMdict sense.
                // Multiple glosses belonging to the same sense are grouped together. 
            ]
        },
        ...
    ]
}
```

## Acknowledgments & Credits

This project depends on some data sources by others, such as:

- Jōyō Kanji list: Character code table for Jōyō Kanji (2010).
- The Kanji GIF/static images from the [jcsirot/kanji.gif](https://github.com/jcsirot/kanji.gif) project
- The JMDict English translation only from [www.edrdg.org](https://www.edrdg.org/jmdict/j_jmdict.html)

## License

- Original code and project materials: MIT License.
- Kanji GIF/static images: CC BY-SA 3.0, from jcsirot/kanji.gif
- JMdict English dictionary data: CC BY-SA 4.0, from EDRDG.
