
``BigDataUtils`` Class Documentation
=================================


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

Utilities for opening and describing big data (out-of-core) datasets: N5 and OME-Zarr containers (local, HTTP(S) or S3), BigDataViewer XML/HDF5 and Imaris files, and regular images, as `SourceAndConverter`s, ``AbstractSpimData`` or ``ImgPlus``. These are the sources displayed by ``Bvv`` and ``Bdv``, e.g., in SNT Stream.


Methods
-------


Getters Methods
~~~~~~~~~~~~~~~


.. py:method:: isHdf5LockingFailure(Throwable)

   Checks if ``t``, or any of its causes, is a ``BigDataUtils.Hdf5LockingException``


.. py:method:: isRemoteUrl(String)

   Whether ``path`` is a remote URL (e.g. ``https://.../dataset.ome.zarr``, ``s3://bucket/key``, ``gs://bucket/key``) rather than a local filesystem path. Also recognizes the same URLs after their scheme separator has been collapsed from "://" to ":/" by ``File``'s own path normalization (see ``restoreUrlScheme(String)``) -- this happens whenever a URL is round-tripped through a ``File``-typed SciJava parameter, e.g. a user typing a URL into ``BigDataLoaderCmd``'s "Main volume" field. Neither Windows drive letters (``C:\...``) nor UNC paths (``\\server\share``) match either form, so local paths are never misidentified


.. py:method:: isSpimDataXml(File)

   Checks whether a file is a BigDataViewer dataset descriptor (i.e., its root element is ``SpimData``). Only the first few KB of the file are read, so this is safe to call on large files. Does not validate the dataset


I/O Operations Methods
~~~~~~~~~~~~~~~~~~~~~~


.. py:method:: writeBdvN5Xml(File, String, long[][], double[], String, int, String)

   


Other Methods
~~~~~~~~~~~~~


.. py:method:: countSources(Object)

   


.. py:method:: describe(String)

   Describes a dataset without reading its pixels: channels, timepoints, chunking and the dimensions and voxel size of each resolution level. Supports N5/OME-Zarr containers (local or remote), Imaris (.ims) and BDV XML datasets, and single-level images (reported as one level).


.. py:method:: geometryOf(Object)

   


.. py:method:: hdf5LockingCommand()

   Returns the single-line command that disables HDF5 file locking on the current platform (to be run in a terminal, before restarting Fiji). Plain ASCII and without quotes, so that it can be pasted in any shell (zsh, bash, Command Prompt) as is


.. py:method:: hdf5LockingInstructions()

   Describes where ``hdf5LockingCommand()`` should be run


.. py:method:: levelOrigin(Source, int, int)

   World position of voxel (0, 0, 0) of a resolution level of a source


.. py:method:: lockImarisReads(AbstractSpimData)

   Serializes all HDF5 reads of an Imaris-backed ``spimData``. BDV's ``HDF5AccessHack`` only synchronizes its byte reads: the short and float reads share a mutable hyperslab selection, so concurrent cell loads (e.g., a parallel crop copy plus viewer fetcher threads) can return cells holding data from the wrong chunk. The loader opens lazily and captures its array loader when an image is first requested, so this must be called before any image is obtained from ``spimData``. Does nothing for other loaders, and leaves ``spimData`` untouched if reflection fails


.. py:method:: openChannel(String, int, int)

   Opens one channel of a dataset at the specified resolution level. See ``openChannel(String, int, int)``.


.. py:method:: patchImsXml(String, String)

   Patches an IMS XML sidecar file, replacing all ``"(name not specified)"`` placeholders with sequential channel names derived from the base name.


.. py:method:: resolveN5Selection(DataSelection, String)

   Builds ``BigDataUtils.N5Sources`` from a user-made ``DataSelection`` (e.g. from an interactive ``DatasetSelectorDialog``), reusing the same source-building logic as the automatic discovery in ``resolvePathToSource(String)``. Intended as a fallback UI for containers whose structure ``resolvePathToSource(String)`` could not resolve on its own.


.. py:method:: resolvePathToSource(String)

   Resolves a file path to an ``AbstractSpimData`` (for ``.ims`` and ``.xml`` files), an ``BigDataUtils.N5Sources`` (for ``.n5``/``.zarr`` containers), or an ``ImgPlus`` (fallback).


.. py:method:: restoreUrlScheme(String)

   Restores a URL's "://" scheme separator if ``File``'s path normalization collapsed it to a single slash (see ``isRemoteUrl(String)``). A no-op if the separator is already intact.


.. py:method:: similar(double, double)

   Compares two calibration values.


.. py:method:: toPathString(File)

   Converts a (possibly user-typed) ``File`` back to the string form expected by this class's methods (e.g., ``describe(String)``, ``openChannel(String, int, int)`` and ``resolvePathToSource(String)``). Intended for SciJava ``File`` parameters (e.g., ``#@File(style="both", persist=false)``) that accept both local paths and remote URLs. ``File#getAbsolutePath()`` mangles remote URLs (e.g., ``https://.../dataset.ome.zarr``) by prepending the current working directory, since a URL scheme is not a recognized absolute-path prefix. Even ``File#getPath()`` is not a clean escape hatch: by the time the typed text becomes a ``File``, its constructor has already collapsed the "://" of the URL to ":/" (consecutive slashes are merged), which is repaired by ``restoreUrlScheme(String)``.


.. py:method:: transformScale(Source, int, int)

   Scale of the transform of a resolution level of a source, per axis: the length of each column of the source-to-world matrix (rotation/shear independent).


See Also
--------

* `Package API <../api_auto/pysnt.util.html#pysnt.util.BigDataUtils>`_
* `BigDataUtils JavaDoc <https://javadoc.scijava.org/SNT/index.html?sc/fiji/snt/util/BigDataUtils.html>`_
* :doc:`Class Index </api_auto/class_index>`
* :doc:`Method Index </api_auto/method_index>`
* :doc:`Constants Index </api_auto/constants_index>`
