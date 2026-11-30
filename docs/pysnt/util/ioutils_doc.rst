
``IOUtils`` Class Documentation
============================


.. toctree::
   :maxdepth: 3
   :caption: Complete API Reference
   :hidden:

   ../api_auto/index
   ../api_auto/pysnt
   ../api_auto/pysnt.analysis
   ../api_auto/pysnt.analysis.graph
   ../api_auto/pysnt.analysis.growth
   ../api_auto/pysnt.analysis.sholl
   ../api_auto/pysnt.analysis.sholl.gui
   ../api_auto/pysnt.analysis.sholl.math
   ../api_auto/pysnt.analysis.sholl.parsers
   ../api_auto/pysnt.annotation
   ../api_auto/pysnt.converters
   ../api_auto/pysnt.converters.chart_converters
   ../api_auto/pysnt.converters.core
   ../api_auto/pysnt.converters.enhancement
   ../api_auto/pysnt.converters.extractors
   ../api_auto/pysnt.converters.graph_converters
   ../api_auto/pysnt.converters.structured_data_converters
   ../api_auto/pysnt.core
   ../api_auto/pysnt.display
   ../api_auto/pysnt.display.core
   ../api_auto/pysnt.display.data_display
   ../api_auto/pysnt.display.utils
   ../api_auto/pysnt.display.visual_display
   ../api_auto/pysnt.gui
   ../api_auto/pysnt.gui.cmds
   ../api_auto/pysnt.io
   ../api_auto/pysnt.tracing
   ../api_auto/pysnt.tracing.artist
   ../api_auto/pysnt.tracing.cost
   ../api_auto/pysnt.tracing.heuristic
   ../api_auto/pysnt.tracing.image
   ../api_auto/pysnt.util
   ../api_auto/pysnt.viewer
   ../api_auto/pysnt.common_module
   ../api_auto/pysnt.config
   ../api_auto/pysnt.gui_utils
   ../api_auto/pysnt.java_utils
   ../api_auto/pysnt.setup_utils
   ../api_auto/method_index
   ../api_auto/class_index
   ../api_auto/constants_index


**Package:** ``sc.fiji.snt.util``

Static utilities for file I/O, namely the detection of reconstruction file formats.


Methods
-------


Getters Methods
~~~~~~~~~~~~~~~


.. py:method:: getImageExtensions()

   Returns the extensions (lower case, without the leading period) of the core image formats. See ``IOUtils.FileType.IMAGE``


.. py:method:: getReconstructionExtensions()

   Returns the extensions (lower case, without the leading period) of the supported reconstruction formats, optionally including "xml". Neurolucida files cannot be told apart from other XML files by name, so "xml" is only suitable for, e.g., file choosers, with files being validated afterwards (see ``isReconstructionFile(File, boolean)``)


.. py:method:: getType(File)

   Classifies a file from its name alone (case-insensitive). The file is not accessed


.. py:method:: isImageFile(File)

   Checks if a file is a core image, based on its extension only. See ``IOUtils.FileType.IMAGE``


.. py:method:: isReconstructionEntry(String)

   Whether a zip entry may be a reconstruction file: by name, and not hidden/macOS resource-fork debris


.. py:method:: isReconstructionFile(File)

   Checks if a file is a reconstruction file. Apart from the extension-only check, XML files are recognized as Neurolucida reconstructions if ``sniffXml`` is true and their header is that of a Neurolucida file. Only the first few KB of XML files are read.


.. py:method:: isReconstructionZip(File)

   Checks if a zip archive holds reconstruction files (and no ROIs). See ``sniffZip(File, int)``


.. py:method:: isSWCEntry(String)

   Whether a zip entry is a SWC file: by name, and not hidden/macOS resource-fork debris


.. py:method:: isSWCFile(File)

   Checks if a file has an SWC extension, i.e., .swc or .eswc (extended SWC, which holds extra columns that are ignored on import). Case-insensitive.


Other Methods
~~~~~~~~~~~~~


.. py:method:: countReconstructionEntries(File)

   Counts the entries of a zip archive that may be reconstruction files, see ``isReconstructionEntry(String)``. May block on slow file systems: do not call it from the Event Dispatch Thread


.. py:method:: deleteRecursively(File)

   Deletes a file or folder, including its contents. Failures are ignored (best effort)


.. py:method:: detectFormat(File)

   Guesses the format of a reconstruction file from its first bytes. See ``detectFormat(InputStream, boolean)``


.. py:method:: disposeHttpClient()

   Releases the resources (idle connections and their threads) of the client returned by ``httpClient()``. It is safe to call at any time: requests in progress are not interrupted and a new client is created on the next request


.. py:method:: extractZip(File, Predicate)

   Extracts the entries of a local zip archive accepted by a filter into a new temporary directory. Same safeguards as ``extractZip(File, boolean)``.


.. py:method:: httpClient()

   Gets the HTTP client shared by SNT's remote loaders (NeuroMorpho, MouseLight, etc.), creating it if needed. Sharing a single client reuses connections and avoids leaving a connection pool, with its background daemon threads for every request. Release it with ``disposeHttpClient()``


.. py:method:: latestSession(File)

   Returns the most recent session folder in a folder of sessions


.. py:method:: listFiles(int, Predicate, File[])

   Flattens files and directories (searched recursively) into a list of files accepted by a filter. The search stops once ``maxFiles`` files have been found, does not descend more than 16 levels below the specified items, and does not follow symbolic links to folders below the specified items (which guards against cycles). Null entries and unreadable directories are skipped. May block on slow file systems: do not call it from the Event Dispatch Thread


.. py:method:: listReconstructionFiles(File[])

   Flattens files and directories (searched recursively) into a list of reconstruction files, as defined by ``isReconstructionFile(File, boolean)`` with ``sniffXml`` set to true. The search stops once ``maxFiles`` files have been found, does not descend more than 16 levels below the specified items, and does not follow symbolic links to folders below the specified items (which guards against cycles). Null entries, unreadable directories and non-reconstruction files are skipped. May block on slow file systems: do not call it from the Event Dispatch Thread


.. py:method:: listReconstructionSources(File[])

   Flattens files and directories (searched recursively) into a list of sources that ``Tree.listFromFile(String)`` can read: reconstruction files (see ``isReconstructionFile(File, boolean)`` with ``sniffXml`` set to true) and zip archives of reconstructions (see ``isReconstructionZip(File)``). Same limits as ``listReconstructionFiles(File...)``. May block on slow file systems: do not call it from the Event Dispatch Thread


.. py:method:: listTopLevelReconstructionFiles(File, int)

   Lists the reconstruction files at the top level of a folder (not recursive), as defined by ``isReconstructionFile(File, boolean)`` with ``sniffXml`` set to true. Unlike ``listReconstructionFiles(File...)``, the search is bounded: at most ``maxFiles`` files are returned (the first ones by name), and at most 10,000 folder entries are examined. Hidden files are skipped, symbolic links are not followed into folders, and an unreadable folder yields the files found so far. May block on slow file systems: do not call it from the Event Dispatch Thread


.. py:method:: sniffZip(File, int)

   Sniffs a zip archive: only the names of its first ``maxEntries`` entries are examined (the archive's central directory is read, but nothing is extracted). May block on slow file systems: do not call it from the Event Dispatch Thread


See Also
--------

* `Package API <../api_auto/pysnt.util.html#pysnt.util.IOUtils>`_
* `IOUtils JavaDoc <https://javadoc.scijava.org/SNT/index.html?sc/fiji/snt/util/IOUtils.html>`_
* :doc:`Class Index </api_auto/class_index>`
* :doc:`Method Index </api_auto/method_index>`
* :doc:`Constants Index </api_auto/constants_index>`
