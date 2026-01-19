**README**
==========

**Project Title:** WikiArticleSaver

**Brief Description:**
Fetches a random Wikipedia article and saves its content for later reference.

**Features:**

* Fetches random Wikipedia article using MediaWiki API
* Saves article content to local file system
* Supports multiple formats (HTML, Markdown, plain text)

**Installation:**

```bash
pip install -r requirements.txt
```

**Usage Examples:**

1. Run the script with default settings:
   ```bash
python wikiarticlesaver.py
```
2. Specify article format and output file:
   ```
python wikiarticlesaver.py --format=html --output=random_article.html
```

3. Use command line arguments for customizing behavior:

   ```python
python wikiarticlesaver.py --randomize_title --skip_section_headers
```

**Project Requirements:**

* Python 3.x
* `wikipedia` library (install with pip)

**Note:** This project uses Wikipedia's MediaWiki API to fetch articles. Please respect the API's usage policy and terms of service.

License: [MIT License](https://opensource.org/licenses/MIT)