
``FigureUtils`` Class Documentation
================================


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


**Package:** ``sc.fiji.snt.viewer``

Convenience entry point for rendering collections of `Tree`s as figures, in 2D (raster or vector) or interactive 3D, as a single scene or as a multi-panel montage. Programmatic counterpart of the "Create Figure..." command.


Methods
-------


Visualization Methods
~~~~~~~~~~~~~~~~~~~~~


.. py:method:: render(Collection, String)

   Convenience method to quickly display a collection of `Tree`s


Other Methods
~~~~~~~~~~~~~


.. py:method:: montage(Collection, String, boolean)

   Renders trees in a multi-panel montage (1 cell/pane). Trees are used as is, i.e., no transformations are applied (see ``render(Collection, String)`` for a version that handles transformation flags).


.. py:method:: singleScene(Collection, String, boolean)

   Renders trees in a single scene. Trees are used as is, i.e., no transformations are applied (see ``render(Collection, String)`` for a version that handles transformation flags).


See Also
--------

* `Package API <../api_auto/pysnt.viewer.html#pysnt.viewer.FigureUtils>`_
* `FigureUtils JavaDoc <https://javadoc.scijava.org/SNT/index.html?sc/fiji/snt/viewer/FigureUtils.html>`_
* :doc:`Class Index </api_auto/class_index>`
* :doc:`Method Index </api_auto/method_index>`
* :doc:`Constants Index </api_auto/constants_index>`
