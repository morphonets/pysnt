
``NeuroMorphoLoader`` Class Documentation
======================================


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


**Package:** ``sc.fiji.snt.io``

Importer for retrieving SWC data from neuromorpho.org. Besides downloading reconstructions, it exposes the metadata, morphometry and query endpoints of the NeuroMorpho REST API.

Three versions of a reconstruction can be retrieved, see ``NeuroMorphoLoader.Version``. By default, ``NeuroMorphoLoader.Version.CCF`` is requested, falling back to ``NeuroMorphoLoader.Version.CNG`` for cells without a CCF registration.


Methods
-------


Getters Methods
~~~~~~~~~~~~~~~


.. py:method:: get(String)

   Convenience method for retrieving SWC data,


.. py:method:: getFieldValues(String)

   Lists the values present in the database for a neuron field.


.. py:method:: getFields()

   Lists the neuron fields that can be used in queries.


.. py:method:: getMorphometry(String)

   Gets the morphometry of a neuron as computed by NeuroMorpho.org.


.. py:method:: getNeuronInfo(String)

   Gets the metadata of a neuron.


.. py:method:: getNeuronNames(Map)

   Same as ``getNeuronNames(Map)``, but stops after retrieving the specified number of names.


.. py:method:: getPartition(String)

   Counts neurons per value of a neuron field.


.. py:method:: getReader(String)

   Gets the SWC data associated with the specified cell ID as a reader


.. py:method:: getReconstructionURL(String)

   Gets the URL of the SWC file associated with the specified cell ID. If the CCF version is requested but not available, the URL of the CNG version is returned.


.. py:method:: getTree(String)

   Gets the collection of Paths for the specified cell ID


.. py:method:: getTrees(Collection)

   Retrieves multiple neurons concurrently, see ``RemoteRetriever``.


.. py:method:: getVersion()

   Gets the version of the SWC files to be retrieved


.. py:method:: isDatabaseAvailable()

   Checks whether a connection to the NeuroMorpho database can be established.


Setters Methods
~~~~~~~~~~~~~~~


.. py:method:: setVersion(Version)

   Sets the version of the SWC files to be retrieved


Other Methods
~~~~~~~~~~~~~


.. py:method:: enableSourceVersion(boolean)

   Enables or disables the use of source version URLs.


See Also
--------

* `Package API <../api_auto/pysnt.io.html#pysnt.io.NeuroMorphoLoader>`_
* `NeuroMorphoLoader JavaDoc <https://javadoc.scijava.org/SNT/index.html?sc/fiji/snt/io/NeuroMorphoLoader.html>`_
* :doc:`Class Index </api_auto/class_index>`
* :doc:`Method Index </api_auto/method_index>`
* :doc:`Constants Index </api_auto/constants_index>`
