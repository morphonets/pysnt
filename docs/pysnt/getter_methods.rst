Filtered Method Index
====================

Methods filtered by: category 'Getters'
Total matching methods: **1405**

Matching Methods
----------------

.. list-table::
   :header-rows: 1
   :widths: 25 25 15 35

   * - Method
     - Class
     - Return Type
     - Description
   * - :meth:`ConvexHull2D.boundarySize`
     - :class:`ConvexHull2D`
     - ``float``
     - Description copied from class: `AbstractConvexHull`
   * - :meth:`ConvexHull3D.boundarySize`
     - :class:`ConvexHull3D`
     - ``float``
     - Description copied from class: `AbstractConvexHull`
   * - :meth:`TreeUtils.canFormContinuousChain`
     - :class:`TreeUtils`
     - ``bool``
     - Checks if a collection of paths can form a spatially continuous chain within a given tolerance.
   * - :meth:`NodeProfiler.cancel`
     - :class:`NodeProfiler`
     - ``None``
     - No description available
   * - :meth:`PathProfiler.cancel`
     - :class:`PathProfiler`
     - ``None``
     - No description available
   * - :meth:`WekaModelLoader.cancel`
     - :class:`WekaModelLoader`
     - ``None``
     - No description available
   * - :meth:`SNT.cancelPath`
     - :class:`SNT`
     - ``None``
     - Cancels the temporary path.
   * - :meth:`SNT.cancelSearch`
     - :class:`SNT`
     - ``None``
     - No description available
   * - :meth:`SNT.cancelTemporary`
     - :class:`SNT`
     - ``None``
     - No description available
   * - :meth:`CrossSectionUtils.computeGridSize`
     - :class:`CrossSectionUtils`
     - ``int``
     - Computes the grid size needed to cover a given physical radius at the specified scale, capped to a maximum.
   * - :meth:`ImgUtils.exceedsVoxelCount`
     - :class:`ImgUtils`
     - ``bool``
     - Checks whether the spatial (X, Y, Z) volume of an `ImgPlus` has more voxels than the given limit. Channel and Time axes...
   * - :meth:`TreeUtils.filterByCableLength`
     - :class:`TreeUtils`
     - ``List[Any]``
     - Returns the subset of trees whose cable length falls within the specified range.
   * - :meth:`TreeUtils.filterBySize`
     - :class:`TreeUtils`
     - ``List[Any]``
     - Returns the subset of trees whose path count falls within the specified range.
   * - :meth:`GrowthAnalyzer.getAbsoluteWindowSize`
     - :class:`GrowthAnalyzer`
     - ``int``
     - No description available
   * - :meth:`SNTUI.getActiveBigViewer`
     - :class:`SNTUI`
     - ``Any``
     - Returns the `AbstractBigViewer` (BVV or BDV) currently tethered to this UI, in particular, Stream mode's own viewer or...
   * - :meth:`SNT.getActiveCanvasPixelOffset`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`ArrayStorageBackend.getAliveIndices`
     - :class:`ArrayStorageBackend`
     - ``Set[Any]``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getAliveIndices`
     - :class:`DiskBackedStorageBackend`
     - ``Set[Any]``
     - No description available
   * - :meth:`SparseStorageBackend.getAliveIndices`
     - :class:`SparseStorageBackend`
     - ``Set[Any]``
     - No description available
   * - :meth:`MouseLightQuerier.getAllIDs`
     - :class:`MouseLightQuerier`
     - ``List[Any]``
     - Gets all available neuron IDs from the database.
   * - :meth:`MouseLightLoader.getAllLoaders`
     - :class:`MouseLightLoader`
     - ``List[Any]``
     - Gets the loaders for all the cells publicly available in the MouseLight database.
   * - :meth:`MultiTreeStatistics.getAllMetrics`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`PathStatistics.getAllMetrics`
     - :class:`PathStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeStatistics.getAllMetrics`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Gets the list of supported metrics.
   * - :meth:`InsectBrainUtils.getAllNeuronIDs`
     - :class:`InsectBrainUtils`
     - ``List[Any]``
     - No description available
   * - :meth:`InsectBrainUtils.getAllSpecies`
     - :class:`InsectBrainUtils`
     - ``List[Any]``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getAnalysis`
     - :class:`ConvexHullAnalyzer`
     - ``Dict[str, Any]``
     - Gets all computed convex hull analysis metrics. Returns a map containing all the computed convex hull metrics and their...
   * - :meth:`RootAngleAnalyzer.getAnalysis`
     - :class:`RootAngleAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`AllenUtils.getAnatomicalPlane`
     - :class:`AllenUtils`
     - ``str``
     - Retrieves the anatomical plane matching the specified cartesian plane.
   * - :meth:`AllenCompartment.getAncestor`
     - :class:`AllenCompartment`
     - ``AllenCompartment``
     - Gets the nth ancestor of this compartment.
   * - :meth:`InsectBrainCompartment.getAncestor`
     - :class:`InsectBrainCompartment`
     - ``Any``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`AllenCompartment.getAncestors`
     - :class:`AllenCompartment`
     - ``List[Any]``
     - Gets the ancestor ontologies of this compartment as a flat (non-hierarchical) list.
   * - :meth:`Path.getAngle`
     - :class:`Path`
     - ``float``
     - Computes the angle between the specified node and its two flanking neighbors. With B being the specified node, A its...
   * - :meth:`PolarProfileStats.getAngleStepSize`
     - :class:`PolarProfileStats`
     - ``float``
     - No description available
   * - :meth:`OBJMesh.getAngleWithLocalDirection`
     - :class:`OBJMesh`
     - ``float``
     - Computes the angle between a direction vector and the local mesh direction at a point. This is useful for e.g.,...
   * - :meth:`RootAngleAnalyzer.getAngles`
     - :class:`RootAngleAnalyzer`
     - ``List[Any]``
     - No description available
   * - :meth:`PolarProfileStats.getAngularDistribution`
     - :class:`PolarProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`PolarProfileStats.getAngularDistributionCoherence`
     - :class:`PolarProfileStats`
     - ``float``
     - No description available
   * - :meth:`Viewer3D.getAnimationAxis`
     - :class:`Viewer3D`
     - ``Any``
     - Gets the current rotation axis for the live animation.
   * - :meth:`Viewer3D.getAnimationMode`
     - :class:`Viewer3D`
     - ``Any``
     - Gets the current animation mode.
   * - :meth:`NodeStatistics.getAnnotatedFrequencies`
     - :class:`NodeStatistics`
     - ``Dict[str, Any]``
     - Retrieves the count frequencies across brain compartment.
   * - :meth:`NodeStatistics.getAnnotatedFrequenciesByHemisphere`
     - :class:`NodeStatistics`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`NodeStatistics.getAnnotatedFrequencyHistogram`
     - :class:`NodeStatistics`
     - ``SNTChart``
     - Retrieves the histogram of count frequencies across brain areas of the specified ontology level across the specified...
   * - :meth:`NodeStatistics.getAnnotatedHistogram`
     - :class:`NodeStatistics`
     - ``SNTChart``
     - Retrieves the histogram of count frequencies across brain areas of the specified ontology level.
   * - :meth:`MultiTreeStatistics.getAnnotatedLength`
     - :class:`MultiTreeStatistics`
     - ``Dict[str, Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getAnnotatedLength`
     - :class:`PathStatistics`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`TreeStatistics.getAnnotatedLength`
     - :class:`TreeStatistics`
     - ``Dict[str, Any]``
     - Retrieves the amount of cable length present on each brain compartment innervated by the analyzed neuron.
   * - :meth:`MultiTreeStatistics.getAnnotatedLengthHistogram`
     - :class:`MultiTreeStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`PathStatistics.getAnnotatedLengthHistogram`
     - :class:`PathStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`TreeStatistics.getAnnotatedLengthHistogram`
     - :class:`TreeStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`MultiTreeStatistics.getAnnotatedLengthsByHemisphere`
     - :class:`MultiTreeStatistics`
     - ``Dict[str, Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getAnnotatedLengthsByHemisphere`
     - :class:`PathStatistics`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`TreeStatistics.getAnnotatedLengthsByHemisphere`
     - :class:`TreeStatistics`
     - ``Dict[str, Any]``
     - Retrieves the amount of cable length present on each brain compartment innervated by the analyzed neuron in the two...
   * - :meth:`NodeStatistics.getAnnotatedNodes`
     - :class:`NodeStatistics`
     - ``Dict[str, Any]``
     - Splits the nodes being analyzed into groups sharing the same brain annotation.
   * - :meth:`PointInImage.getAnnotation`
     - :class:`PointInImage`
     - ``Any``
     - No description available
   * - :meth:`SNTPoint.getAnnotation`
     - :class:`SNTPoint`
     - ``Any``
     - No description available
   * - :meth:`SWCPoint.getAnnotation`
     - :class:`SWCPoint`
     - ``Any``
     - No description available
   * - :meth:`SeedPoint.getAnnotation`
     - :class:`SeedPoint`
     - ``Any``
     - No description available
   * - :meth:`Viewer3D.getAnnotation`
     - :class:`Viewer3D`
     - ``Annotation3D``
     - Gets the annotation associated with the specified label.
   * - :meth:`InsectBrainLoader.getAnnotations`
     - :class:`InsectBrainLoader`
     - ``List[Any]``
     - Gets the brain compartment annotations for this neuron.
   * - :meth:`MultiTreeStatistics.getAnnotations`
     - :class:`MultiTreeStatistics`
     - ``Set[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getAnnotations`
     - :class:`PathStatistics`
     - ``Set[Any]``
     - No description available
   * - :meth:`TreeStatistics.getAnnotations`
     - :class:`TreeStatistics`
     - ``Set[Any]``
     - Retrieves the brain compartments (neuropil labels) associated with the Tree being measured innervated by the analyzed...
   * - :meth:`Viewer3D.getAnnotations`
     - :class:`Viewer3D`
     - ``List[Any]``
     - Returns all annotations added to this viewer.
   * - :meth:`TracerCanvas.getAnnotationsColor`
     - :class:`TracerCanvas`
     - ``Any``
     - No description available
   * - :meth:`Path.getApproximatedSurface`
     - :class:`Path`
     - ``float``
     - Returns an estimated surface area of this path, treating each inter-node segment as a frustum.
   * - :meth:`Tree.getApproximatedSurface`
     - :class:`Tree`
     - ``float``
     - Retrieves an approximate estimate of Tree's surface are by approximating the surface area of each path, and summing to...
   * - :meth:`Path.getApproximatedVolume`
     - :class:`Path`
     - ``float``
     - Returns an estimated volume of this path. The most accurate volume of each path segment would be the volume of a convex...
   * - :meth:`Tree.getApproximatedVolume`
     - :class:`Tree`
     - ``float``
     - Retrieves an approximate estimate of Tree's volume by approximating the volume of each path, and summing to total. The...
   * - :meth:`Tree.getAssignedValue`
     - :class:`Tree`
     - ``float``
     - Retrieves the numeric property assigned to this Tree.
   * - :meth:`SNTPrefs.getAutoLoadToolbarButton`
     - :class:`SNTPrefs`
     - ``bool``
     - Gets whether the SNT button is auto-installed in the IJ toolbar at Fiji startup.
   * - :meth:`SNTPrefs.getAutoSelectionOfFinishedPath`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`SNTPrefs.getAutosaveFile`
     - :class:`SNTPrefs`
     - ``str``
     - No description available
   * - :meth:`MultiTreeColorMapper.getAvailableHeatmapLuts`
     - :class:`MultiTreeColorMapper`
     - ``Set[Any]``
     - No description available
   * - :meth:`NodeColorMapper.getAvailableHeatmapLuts`
     - :class:`NodeColorMapper`
     - ``Set[Any]``
     - No description available
   * - :meth:`TreeColorMapper.getAvailableHeatmapLuts`
     - :class:`TreeColorMapper`
     - ``Set[Any]``
     - No description available
   * - :meth:`Viewer2D.getAvailableHeatmapLuts`
     - :class:`Viewer2D`
     - ``Set[Any]``
     - No description available
   * - :meth:`MultiTreeColorMapper.getAvailableLuts`
     - :class:`MultiTreeColorMapper`
     - ``Set[Any]``
     - No description available
   * - :meth:`NodeColorMapper.getAvailableLuts`
     - :class:`NodeColorMapper`
     - ``Set[Any]``
     - Gets the available LUTs.
   * - :meth:`TreeColorMapper.getAvailableLuts`
     - :class:`TreeColorMapper`
     - ``Set[Any]``
     - No description available
   * - :meth:`Viewer2D.getAvailableLuts`
     - :class:`Viewer2D`
     - ``Set[Any]``
     - No description available
   * - :meth:`SNT.getAverageSeparation`
     - :class:`SNT`
     - ``float``
     - No description available
   * - :meth:`StrahlerAnalyzer.getAvgBifurcationRatio`
     - :class:`StrahlerAnalyzer`
     - ``float``
     - No description available
   * - :meth:`MultiTreeStatistics.getAvgBranchLength`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getAvgBranchLength`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getAvgBranchLength`
     - :class:`TreeStatistics`
     - ``float``
     - Gets average length for all the branches of the analyzed tree.
   * - :meth:`MultiTreeStatistics.getAvgContraction`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getAvgContraction`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getAvgContraction`
     - :class:`TreeStatistics`
     - ``float``
     - Gets average `contraction` for all the branches of the analyzed tree.
   * - :meth:`StrahlerAnalyzer.getAvgContractions`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`StrahlerAnalyzer.getAvgExtensionAngle`
     - :class:`StrahlerAnalyzer`
     - ``float``
     - Gets the average relative extension angle for branches of a specific Strahler order.
   * - :meth:`StrahlerAnalyzer.getAvgExtensionAngles`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - Gets a map of average relative extension angles for all Strahler orders.
   * - :meth:`MultiTreeStatistics.getAvgFractalDimension`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getAvgFractalDimension`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getAvgFractalDimension`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the average fractal dimension of the analyzed tree. Note that branches with less than 5 points are ignored during...
   * - :meth:`MultiTreeStatistics.getAvgFragmentation`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getAvgFragmentation`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getAvgFragmentation`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the average no. of nodes (fragmentation) for all the branches of the analyzed tree.
   * - :meth:`StrahlerAnalyzer.getAvgFragmentations`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`MultiTreeStatistics.getAvgPartitionAsymmetry`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getAvgPartitionAsymmetry`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getAvgPartitionAsymmetry`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the average partition asymmetry of the analyzed tree. Note that branch points with more than 2 children are...
   * - :meth:`MultiTreeStatistics.getAvgRemoteBifAngle`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getAvgRemoteBifAngle`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getAvgRemoteBifAngle`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the average remote bifurcation angle of the analyzed tree. Note that branch points with more than 2 children are...
   * - :meth:`TreeToRaster.getAxialRes`
     - :class:`TreeToRaster`
     - ``float``
     - Gets the axial (z) voxel size.
   * - :meth:`AllenUtils.getAxisDefiningSagittalPlane`
     - :class:`AllenUtils`
     - ``int``
     - Gets the axis defining the sagittal plane.
   * - :meth:`DirectedWeightedGraph.getBPs`
     - :class:`DirectedWeightedGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`DirectedWeightedSubgraph.getBPs`
     - :class:`DirectedWeightedSubgraph`
     - ``List[Any]``
     - No description available
   * - :meth:`Tree.getBPs`
     - :class:`Tree`
     - ``List[Any]``
     - Gets the branch points (junctions) of the graph. This is simply an alias for `DirectedWeightedGraph.getBPs()`.
   * - :meth:`ArrayStorageBackend.getBackendType`
     - :class:`ArrayStorageBackend`
     - ``str``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getBackendType`
     - :class:`DiskBackedStorageBackend`
     - ``str``
     - No description available
   * - :meth:`SparseStorageBackend.getBackendType`
     - :class:`SparseStorageBackend`
     - ``str``
     - No description available
   * - :meth:`AutoTraceConfig.getBackgroundThreshold`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`SNTUtils.getBackupCopies`
     - :class:`SNTUtils`
     - ``List[Any]``
     - Returns all timestamped backup copies in the specified location. Convenience method that matches all traces files with...
   * - :meth:`SNTPrefs.getBackupDir`
     - :class:`SNTPrefs`
     - ``str``
     - Returns the backup directory, or null if workspace doesn't exist. Does NOT create directories.
   * - :meth:`PersistenceAnalyzer.getBarcode`
     - :class:`PersistenceAnalyzer`
     - ``List[Any]``
     - Gets the persistence barcode for the specified filter function. The barcode is a simplified representation of the...
   * - :meth:`Annotation3D.getBarycentre`
     - :class:`Annotation3D`
     - ``SNTPoint``
     - Returns the center of this annotation bounding box.
   * - :meth:`GrowthAnalyzer.getBaseThresholdFraction`
     - :class:`GrowthAnalyzer`
     - ``float``
     - No description available
   * - :meth:`SNT.getBatchRetraceChannelFrame`
     - :class:`SNT`
     - ``List[int]``
     - No description available
   * - :meth:`Bdv.getBdvHandle`
     - :class:`Bdv`
     - ``Any``
     - Returns the underlying `BdvHandle` that manages sources and the viewer state.
   * - :meth:`StrahlerAnalyzer.getBifurcationRatios`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`SNTPrefs.getBigViewerPickRadius`
     - :class:`SNTPrefs`
     - ``float``
     - No description available
   * - :meth:`SNTUI.getBookmarkManager`
     - :class:`SNTUI`
     - ``BookmarkManager``
     - Gets the Bookmark Manager pane.
   * - :meth:`SNTPrefs.getBoolean`
     - :class:`SNTPrefs`
     - ``bool``
     - Gets a persisted key as a `boolean`.
   * - :meth:`ConvexHullAnalyzer.getBoundarySize`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - Gets the boundary size (perimeter for 2D hulls or surface area for 3D hulls) of the convex hull.
   * - :meth:`Bdv.getBoundingBox`
     - :class:`Bdv`
     - ``BoundingBox``
     - No description available
   * - :meth:`Bvv.getBoundingBox`
     - :class:`Bvv`
     - ``BoundingBox``
     - No description available
   * - :meth:`OBJMesh.getBoundingBox`
     - :class:`OBJMesh`
     - ``BoundingBox``
     - Gets the minimum bounding box of this mesh.
   * - :meth:`PathAndFillManager.getBoundingBox`
     - :class:`PathAndFillManager`
     - ``BoundingBox``
     - Returns the BoundingBox enclosing all nodes of all existing Paths.
   * - :meth:`Tree.getBoundingBox`
     - :class:`Tree`
     - ``BoundingBox``
     - Gets the bounding box associated with this tree.
   * - :meth:`GroupedTreeStatistics.getBoxPlot`
     - :class:`GroupedTreeStatistics`
     - ``SNTChart``
     - Assembles a Box and Whisker Plot for the specified feature.
   * - :meth:`MultiTreeStatistics.getBoxPlot`
     - :class:`MultiTreeStatistics`
     - ``SNTChart``
     - Assembles a Box and Whisker Plot for the specified measurement (cell morphometry).
   * - :meth:`ConvexHullAnalyzer.getBoxivity`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - Gets the boxivity of the convex hull, which measures how box-like the convex hull is. Values closer to 1 indicate a...
   * - :meth:`InsectBrainUtils.getBrainCompartments`
     - :class:`InsectBrainUtils`
     - ``List[Any]``
     - No description available
   * - :meth:`InsectBrainUtils.getBrainJSON`
     - :class:`InsectBrainUtils`
     - ``Any``
     - No description available
   * - :meth:`InsectBrainUtils.getBrainMeshes`
     - :class:`InsectBrainUtils`
     - ``List[Any]``
     - No description available
   * - :meth:`StrahlerAnalyzer.getBranchCounts`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`Path.getBranchPoint`
     - :class:`Path`
     - ``PointInImage``
     - Gets the branch point (junction) where this path starts, i.e., connects to its parent path.
   * - :meth:`StrahlerAnalyzer.getBranchPointCounts`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`Path.getBranchPointIndex`
     - :class:`Path`
     - ``int``
     - Gets the index of the branch point in the parent path.
   * - :meth:`MultiTreeStatistics.getBranchPoints`
     - :class:`MultiTreeStatistics`
     - ``Set[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`Path.getBranchPoints`
     - :class:`Path`
     - ``Set[Any]``
     - This is a version of `findJunctions()` ensuring that a junction node is only retrieved once even if multiple child...
   * - :meth:`PathStatistics.getBranchPoints`
     - :class:`PathStatistics`
     - ``Set[Any]``
     - No description available
   * - :meth:`TreeStatistics.getBranchPoints`
     - :class:`TreeStatistics`
     - ``Set[Any]``
     - Gets the position of all the branch points in the analyzed tree associated with the specified annotation.
   * - :meth:`AutoTraceConfig.getBranchTuneMaxAngle`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`MultiTreeStatistics.getBranches`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getBranches`
     - :class:`PathStatistics`
     - ``List[Any]``
     - Gets all the paths being analyzed as branches. In PathStatistics, all paths are considered as branches since each path...
   * - :meth:`StrahlerAnalyzer.getBranches`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`TreeStatistics.getBranches`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Gets all the branches in the analyzed tree. A branch is defined as the Path composed of all the nodes between two...
   * - :meth:`LinearProfileStats.getBranchingIndex`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`DirectedWeightedGraph.getBreadthFirstIterator`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`SNTPrefs.getBvvCacheMB`
     - :class:`SNTPrefs`
     - ``int``
     - No description available
   * - :meth:`SNTPrefs.getBvvFetchers`
     - :class:`SNTPrefs`
     - ``int``
     - No description available
   * - :meth:`SNTPrefs.getBvvMaxStep`
     - :class:`SNTPrefs`
     - ``float``
     - No description available
   * - :meth:`SNTPrefs.getBvvRenderQuality`
     - :class:`SNTPrefs`
     - ``str``
     - No description available
   * - :meth:`ImpUtils.getCT`
     - :class:`ImpUtils`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeStatistics.getCableLength`
     - :class:`MultiTreeStatistics`
     - ``float``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getCableLength`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getCableLength`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the cable length associated with the specified compartment (neuropil label).
   * - :meth:`MultiTreeStatistics.getCableLengthNorm`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getCableLengthNorm`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getCableLengthNorm`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the cable length associated with the specified compartment (neuropil label) as a ratio of total length.
   * - :meth:`SNTUtils.getCacheDir`
     - :class:`SNTUtils`
     - ``str``
     - Returns SNT's own scratch/cache directory, used by disk-backed operations (e.g. `DiskBackedStorageBackend`, `Lazy`)....
   * - :meth:`SNTUtils.getCacheDirSize`
     - :class:`SNTUtils`
     - ``int``
     - Computes the on-disk size of `getCacheDir()`. This walks the whole cache tree, so it can be slow once many files have...
   * - :meth:`BvvUtils.getCachePrefMB`
     - :class:`BvvUtils`
     - ``int``
     - No description available
   * - :meth:`Bdv.getCalibration`
     - :class:`Bdv`
     - ``List[float]``
     - No description available
   * - :meth:`BoundingBox.getCalibration`
     - :class:`BoundingBox`
     - ``Any``
     - Creates a Calibration object using information from this BoundingBox
   * - :meth:`Bvv.getCalibration`
     - :class:`Bvv`
     - ``List[float]``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`ImgUtils.getCalibration`
     - :class:`ImgUtils`
     - ``Any``
     - Extracts ImageJ1 Calibration from ImgPlus axes, including origin offsets.
   * - :meth:`NeurolucidaImporter.getCalibration`
     - :class:`NeurolucidaImporter`
     - ``List[float]``
     - Returns the spatial calibration parsed from the file header.
   * - :meth:`Path.getCalibration`
     - :class:`Path`
     - ``Any``
     - Gets the spatial calibration of this Path.
   * - :meth:`SNT.getCalibration`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`DiskBackedGWDTTracer.getCaliperFraction`
     - :class:`DiskBackedGWDTTracer`
     - ``float``
     - No description available
   * - :meth:`GWDTTracer.getCaliperFraction`
     - :class:`GWDTTracer`
     - ``float``
     - No description available
   * - :meth:`SparseGWDTTracer.getCaliperFraction`
     - :class:`SparseGWDTTracer`
     - ``float``
     - No description available
   * - :meth:`SNT.getCanvas`
     - :class:`SNT`
     - ``TracerCanvas``
     - No description available
   * - :meth:`TracerCanvas.getCanvasLabel`
     - :class:`TracerCanvas`
     - ``str``
     - No description available
   * - :meth:`Path.getCanvasOffset`
     - :class:`Path`
     - ``Any``
     - Returns the translation offset used to render this Path in a `TracerCanvas`.
   * - :meth:`Tree.getCanvasOffset`
     - :class:`Tree`
     - ``Any``
     - Returns the canvas offset of this tree.
   * - :meth:`AllenUtils.getCartesianPlane`
     - :class:`AllenUtils`
     - ``str``
     - Retrieves the Cartesian plane matching the specified anatomical plane.
   * - :meth:`TreeParser.getCenter`
     - :class:`TreeParser`
     - ``PointInImage``
     - No description available
   * - :meth:`LinearProfileStats.getCenteredMaximum`
     - :class:`LinearProfileStats`
     - ``Any``
     - No description available
   * - :meth:`BoundingBox.getCentroid`
     - :class:`BoundingBox`
     - ``SNTPoint``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getCentroid`
     - :class:`ConvexHullAnalyzer`
     - ``PointInImage``
     - No description available
   * - :meth:`LinearProfileStats.getCentroid`
     - :class:`LinearProfileStats`
     - ``Any``
     - No description available
   * - :meth:`OBJMesh.getCentroid`
     - :class:`OBJMesh`
     - ``SNTPoint``
     - Returns the spatial centroid of the specified (hemi)mesh.
   * - :meth:`ImpUtils.getChannel`
     - :class:`ImpUtils`
     - ``Any``
     - No description available
   * - :meth:`Path.getChannel`
     - :class:`Path`
     - ``int``
     - Gets the hyperstack channel associated with this Path.
   * - :meth:`SNT.getChannel`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`SNT.getChannelCount`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`ImpUtils.getChannelStack`
     - :class:`ImpUtils`
     - ``Any``
     - Returns a lightweight read-only view of a single channel as an ImageStack. Unlike `getChannel(ImagePlus, int)`, the...
   * - :meth:`Viewer2D.getChart`
     - :class:`Viewer2D`
     - ``SNTChart``
     - Gets the current viewer as a `SNTChart` object
   * - :meth:`AllenCompartment.getChildren`
     - :class:`AllenCompartment`
     - ``List[Any]``
     - Gets the child ontologies of this compartment as a flat (non-hierarchical) list.
   * - :meth:`Path.getChildren`
     - :class:`Path`
     - ``List[Any]``
     - Gets the list of child paths that branch from this path. Returns the collection of paths that have this path as their...
   * - :meth:`ImageParser2D.getCircumferencePoints`
     - :class:`ImageParser2D`
     - ``List[List[int]]``
     - No description available
   * - :meth:`ImageParser3D.getCircumferencePoints`
     - :class:`ImageParser3D`
     - ``List[List[int]]``
     - No description available
   * - :meth:`Annotation3D.getColor`
     - :class:`Annotation3D`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeColorMapper.getColor`
     - :class:`MultiTreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`NodeColorMapper.getColor`
     - :class:`NodeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`Path.getColor`
     - :class:`Path`
     - ``Any``
     - Gets the color of this Path
   * - :meth:`SWCPoint.getColor`
     - :class:`SWCPoint`
     - ``Any``
     - Gets the color of this point.
   * - :meth:`Tree.getColor`
     - :class:`Tree`
     - ``Any``
     - Gets the color assigned to this Tree.
   * - :meth:`TreeColorMapper.getColor`
     - :class:`TreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`Viewer2D.getColor`
     - :class:`Viewer2D`
     - ``Any``
     - No description available
   * - :meth:`Viewer3D.getColorCodeLabel`
     - :class:`Viewer3D`
     - ``str``
     - Gets the label (measurement and unit, e.g., "Path length (µm)") of the last color coding performed through...
   * - :meth:`SeedOverlay.getColorMode`
     - :class:`SeedOverlay`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeColorMapper.getColorRGB`
     - :class:`MultiTreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`NodeColorMapper.getColorRGB`
     - :class:`NodeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`Path.getColorRGB`
     - :class:`Path`
     - ``Any``
     - Gets the color of this Path
   * - :meth:`TreeColorMapper.getColorRGB`
     - :class:`TreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`Viewer2D.getColorRGB`
     - :class:`Viewer2D`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeColorMapper.getColorTable`
     - :class:`MultiTreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`NodeColorMapper.getColorTable`
     - :class:`NodeColorMapper`
     - ``Any``
     - Description copied from class: `ColorMapper`
   * - :meth:`SeedOverlay.getColorTable`
     - :class:`SeedOverlay`
     - ``Any``
     - No description available
   * - :meth:`TreeColorMapper.getColorTable`
     - :class:`TreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`Viewer2D.getColorTable`
     - :class:`Viewer2D`
     - ``Any``
     - No description available
   * - :meth:`SeedOverlay.getColorTableName`
     - :class:`SeedOverlay`
     - ``str``
     - No description available
   * - :meth:`SNTTable.getColumnHeaders`
     - :class:`SNTTable`
     - ``List[Any]``
     - No description available
   * - :meth:`ShollTable.getColumnHeaders`
     - :class:`ShollTable`
     - ``List[Any]``
     - No description available
   * - :meth:`SNTUI.getCommandFinder`
     - :class:`SNTUI`
     - ``Any``
     - Returns the command palette instance, so that other components can register their own entries into it.
   * - :meth:`ConvexHullAnalyzer.getCompactness`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - No description available
   * - :meth:`AllenUtils.getCompartment`
     - :class:`AllenUtils`
     - ``AllenCompartment``
     - Constructs a compartment from its CCF name or acronym
   * - :meth:`DirectedWeightedGraph.getComponents`
     - :class:`DirectedWeightedGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeUtils.getConnectedTree`
     - :class:`TreeUtils`
     - ``Tree``
     - Gets the connected tree (component) containing the given path. This traverses up to the root and then collects all...
   * - :meth:`ConvexHullAnalyzer.getContext`
     - :class:`ConvexHullAnalyzer`
     - ``Any``
     - No description available
   * - :meth:`SNT.getContext`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNTService.getContext`
     - :class:`SNTService`
     - ``Any``
     - No description available
   * - :meth:`SNTUtils.getContext`
     - :class:`SNTUtils`
     - ``Any``
     - Convenience method to access the context of the running Fiji instance
   * - :meth:`Path.getContraction`
     - :class:`Path`
     - ``float``
     - Returns the ratio between the "Euclidean distance" of this path and its length. The Euclidean distance of this path is...
   * - :meth:`MultiTreeStatistics.getConvexAnalyzer`
     - :class:`MultiTreeStatistics`
     - ``ConvexHullAnalyzer``
     - No description available
   * - :meth:`PathStatistics.getConvexAnalyzer`
     - :class:`PathStatistics`
     - ``ConvexHullAnalyzer``
     - No description available
   * - :meth:`TreeStatistics.getConvexAnalyzer`
     - :class:`TreeStatistics`
     - ``ConvexHullAnalyzer``
     - Gets the `ConvexHullAnalyzer` instance associated with this TreeStatistics instance.
   * - :meth:`Tree.getConvexHull`
     - :class:`Tree`
     - ``Any``
     - Retrieves the convex hull of this tree.
   * - :meth:`MultiTreeStatistics.getConvexHullMetric`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getConvexHullMetric`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getConvexHullMetric`
     - :class:`TreeStatistics`
     - ``float``
     - Convenience method to obtain a single-value metric from `ConvexHullAnalyzer`
   * - :meth:`PointInImage.getCoordinateOnAxis`
     - :class:`PointInImage`
     - ``float``
     - Gets the coordinate along the specified axis.
   * - :meth:`SNTPoint.getCoordinateOnAxis`
     - :class:`SNTPoint`
     - ``float``
     - No description available
   * - :meth:`SWCPoint.getCoordinateOnAxis`
     - :class:`SWCPoint`
     - ``float``
     - No description available
   * - :meth:`SeedPoint.getCoordinateOnAxis`
     - :class:`SeedPoint`
     - ``float``
     - No description available
   * - :meth:`PathAndFillManager.getCorrespondences`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - For each point in this PathAndFillManager, find the corresponding point on the other one. If there's no corresponding...
   * - :meth:`SNT.getCostType`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`BookmarkManager.getCount`
     - :class:`BookmarkManager`
     - ``int``
     - Returns the number of bookmarks.
   * - :meth:`Profile.getCountAtRadius`
     - :class:`Profile`
     - ``float``
     - No description available
   * - :meth:`RootAngleAnalyzer.getCramerVonMisesStatistic`
     - :class:`RootAngleAnalyzer`
     - ``float``
     - Computes the Cramér-von Mises statistic between computed root angles and fitted von Mises distribution. A value of 0...
   * - :meth:`ImpUtils.getCropMetadata`
     - :class:`ImpUtils`
     - ``Any``
     - Retrieves the metadata stored by `setCropMetadata(ImagePlus, long[], int, int)`.
   * - :meth:`ImgUtils.getCtSlice`
     - :class:`ImgUtils`
     - ``Any``
     - Extracts a channel/time slice by squeezing singleton dimensions. Convenience overload that removes any singleton...
   * - :meth:`ImgUtils.getCtSlice3d`
     - :class:`ImgUtils`
     - ``Any``
     - Get a view of the `ImagePlus` at the specified channel and frame.
   * - :meth:`SNTUI.getCurationManager`
     - :class:`SNTUI`
     - ``CurationManager``
     - Returns the Curation Manager (Curation Assistant).
   * - :meth:`PlausibilityCalibrator.getCurationsDirectory`
     - :class:`PlausibilityCalibrator`
     - ``str``
     - No description available
   * - :meth:`ImpUtils.getCurrentImage`
     - :class:`ImpUtils`
     - ``Any``
     - No description available
   * - :meth:`SNT.getCurrentPath`
     - :class:`SNT`
     - ``Path``
     - No description available
   * - :meth:`GWDTTracerFactory.getCurrentThresholds`
     - :class:`GWDTTracerFactory`
     - ``List[int]``
     - No description available
   * - :meth:`Bdv.getCurrentTimepoint`
     - :class:`Bdv`
     - ``int``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getCurrentTimepoint`
     - :class:`Bvv`
     - ``int``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`PlausibilityMonitor.getCurrentWarnings`
     - :class:`PlausibilityMonitor`
     - ``List[Any]``
     - No description available
   * - :meth:`TracerCanvas.getCursorPos`
     - :class:`TracerCanvas`
     - ``Any``
     - No description available
   * - :meth:`MouseLightLoader.getDOI`
     - :class:`MouseLightLoader`
     - ``str``
     - Gets the DOI for this neuron.
   * - :meth:`PolarProfileStats.getDataMode`
     - :class:`PolarProfileStats`
     - ``Any``
     - No description available
   * - :meth:`ShollStats.getDataMode`
     - :class:`ShollStats`
     - ``Any``
     - No description available
   * - :meth:`SNT.getDataset`
     - :class:`SNT`
     - ``Any``
     - Gets the Image being traced as Dataset. If the loaded image has been closed, cached pixel data is returned as per...
   * - :meth:`SNTUtils.getDecimalFormat`
     - :class:`SNTUtils`
     - ``Any``
     - No description available
   * - :meth:`PlausibilityMonitor.getDeepCheck`
     - :class:`PlausibilityMonitor`
     - ``Any``
     - No description available
   * - :meth:`PlausibilityMonitor.getDeepChecks`
     - :class:`PlausibilityMonitor`
     - ``List[Any]``
     - No description available
   * - :meth:`SNT.getDefaultCanvasPixelOffset`
     - :class:`SNT`
     - ``Any``
     - Public wrapper around `defaultCanvasPixelOffset()`, for callers outside this class that need the crop-independent...
   * - :meth:`SNTChart.getDefaultDirectoryForSaveAs`
     - :class:`SNTChart`
     - ``str``
     - No description available
   * - :meth:`SNTPrefs.getDefaultLookAndFeel`
     - :class:`SNTPrefs`
     - ``str``
     - No description available
   * - :meth:`Bdv.getDefaultMarkerColor`
     - :class:`Bdv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getDefaultMarkerColor`
     - :class:`Bvv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bdv.getDefaultMarkerSize`
     - :class:`Bdv`
     - ``float``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getDefaultMarkerSize`
     - :class:`Bvv`
     - ``float``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bdv.getDefaultRenderingStyle`
     - :class:`Bdv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getDefaultRenderingStyle`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`DelineationsManager.getDelineationROIs`
     - :class:`DelineationsManager`
     - ``List[Any]``
     - No description available
   * - :meth:`SNTUI.getDelineationsManager`
     - :class:`SNTUI`
     - ``DelineationsManager``
     - Gets the Delineations Manager pane.
   * - :meth:`RootAngleAnalyzer.getDensityPlot`
     - :class:`RootAngleAnalyzer`
     - ``SNTChart``
     - No description available
   * - :meth:`MultiTreeStatistics.getDepth`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getDepth`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`SNT.getDepth`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getDepth`
     - :class:`TreeStatistics`
     - ``float``
     - Returns the depth of the `BoundingBox` box of the tree being measured
   * - :meth:`DirectedWeightedGraph.getDepthFirstIterator`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`DirectedWeightedSubgraph.getDepthFirstIterator`
     - :class:`DirectedWeightedSubgraph`
     - ``Any``
     - No description available
   * - :meth:`NodeStatistics.getDescriptiveStatistics`
     - :class:`NodeStatistics`
     - ``Any``
     - Computes the `DescriptiveStatistics` for the specified measurement.
   * - :meth:`RootAngleAnalyzer.getDescriptiveStatistics`
     - :class:`RootAngleAnalyzer`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeStatistics.getDescriptiveStats`
     - :class:`MultiTreeStatistics`
     - ``Any``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getDescriptiveStats`
     - :class:`PathStatistics`
     - ``Any``
     - No description available
   * - :meth:`TreeStatistics.getDescriptiveStats`
     - :class:`TreeStatistics`
     - ``Any``
     - Computes the `DescriptiveStatistics` for the specified measurement.
   * - :meth:`PersistenceAnalyzer.getDescriptors`
     - :class:`PersistenceAnalyzer`
     - ``List[Any]``
     - Gets a list of supported descriptor functions for persistence analysis. Returns the string identifiers for all...
   * - :meth:`NormalizedProfileStats.getDeterminationRatio`
     - :class:`NormalizedProfileStats`
     - ``float``
     - No description available
   * - :meth:`BoundingBox.getDiagonal`
     - :class:`BoundingBox`
     - ``float``
     - Gets the box diagonal
   * - :meth:`PersistenceAnalyzer.getDiagram`
     - :class:`PersistenceAnalyzer`
     - ``List[Any]``
     - Gets the persistence diagram for the specified filter function. The persistence diagram is the core output of the...
   * - :meth:`PersistenceAnalyzer.getDiagramNodes`
     - :class:`PersistenceAnalyzer`
     - ``List[Any]``
     - Gets the tree nodes associated with each point in the persistence diagram. This method returns the actual `SWCPoint`...
   * - :meth:`BoundingBox.getDimensions`
     - :class:`BoundingBox`
     - ``List[float]``
     - Gets this BoundingBox dimensions.
   * - :meth:`SNTPrefs.getDisplayCustomPathColors`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`Bdv.getDisplayRadii`
     - :class:`Bdv`
     - ``bool``
     - Returns whether paths are rendered as frusta (true) or centerlines (false).
   * - :meth:`Bvv.getDisplayRadii`
     - :class:`Bvv`
     - ``bool``
     - Returns whether paths are currently rendered with per-node radii as tapered frusta (`true`) or as simple lines...
   * - :meth:`Bdv.getDisplayRange`
     - :class:`Bdv`
     - ``List[float]``
     - No description available
   * - :meth:`Bvv.getDisplayRange`
     - :class:`Bvv`
     - ``List[float]``
     - No description available
   * - :meth:`OBJMesh.getDisplayedHemisphere`
     - :class:`OBJMesh`
     - ``str``
     - Returns the currently displayed hemisphere: "left", "right", or "both".
   * - :meth:`ArrayStorageBackend.getDistance`
     - :class:`ArrayStorageBackend`
     - ``float``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getDistance`
     - :class:`DiskBackedStorageBackend`
     - ``float``
     - No description available
   * - :meth:`SparseStorageBackend.getDistance`
     - :class:`SparseStorageBackend`
     - ``float``
     - No description available
   * - :meth:`FillerThread.getDistanceAtPoint`
     - :class:`FillerThread`
     - ``float``
     - No description available
   * - :meth:`SNTColor.getDistinctColors`
     - :class:`SNTColor`
     - ``List[Any]``
     - Returns distinct colors based on Kenneth Kelly's 22 colors of maximum contrast (black and white excluded). More details...
   * - :meth:`SNTColor.getDistinctColorsAWT`
     - :class:`SNTColor`
     - ``List[Any]``
     - No description available
   * - :meth:`SNTColor.getDistinctColorsColorblindSafe`
     - :class:`SNTColor`
     - ``List[Any]``
     - Returns distinct colors from the Okabe-Ito colorblind-safe palette, cycling through its 6 hues once `nColors` exceeds...
   * - :meth:`SNTColor.getDistinctColorsColorblindSafeAWT`
     - :class:`SNTColor`
     - ``List[Any]``
     - AWT variant of `getDistinctColorsColorblindSafe(int)`
   * - :meth:`SNTColor.getDistinctColorsHex`
     - :class:`SNTColor`
     - ``List[str]``
     - Returns distinct colors based on Kenneth Kelly's 22 colors of maximum contrast (black and white excluded) as Hex...
   * - :meth:`Bdv.getDownsamplingFactors`
     - :class:`Bdv`
     - ``List[float]``
     - No description available
   * - :meth:`Bvv.getDownsamplingFactors`
     - :class:`Bvv`
     - ``List[float]``
     - No description available
   * - :meth:`SNT.getDrawDiameters`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`Annotation3D.getDrawable`
     - :class:`Annotation3D`
     - ``Any``
     - Returns the AbstractDrawable associated with this annotation.
   * - :meth:`OBJMesh.getDrawable`
     - :class:`OBJMesh`
     - ``Any``
     - Returns the `DrawableVBO` associated with this mesh
   * - :meth:`ConvexHullAnalyzer.getEccentricity`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - No description available
   * - :meth:`AnnotationGraph.getEdgeColor`
     - :class:`AnnotationGraph`
     - ``Any``
     - No description available
   * - :meth:`DirectedWeightedGraph.getEdgeColor`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`SNTGraph.getEdgeColor`
     - :class:`SNTGraph`
     - ``Any``
     - No description available
   * - :meth:`AnnotationGraph.getEdgeColorRGBMap`
     - :class:`AnnotationGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`DirectedWeightedGraph.getEdgeColorRGBMap`
     - :class:`DirectedWeightedGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`SNTGraph.getEdgeColorRGBMap`
     - :class:`SNTGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`SNT.getEditModeBlocker`
     - :class:`SNT`
     - ``str``
     - As `getEditModeBlocker()`, for front-ends that select the path to be edited themselves (e.g., the one nearest to the...
   * - :meth:`Path.getEditableNodeIndex`
     - :class:`Path`
     - ``int``
     - Gets the position of the node tagged as 'editable', if any.
   * - :meth:`TracerCanvas.getEitherSide`
     - :class:`TracerCanvas`
     - ``int``
     - No description available
   * - :meth:`SNTUtils.getElapsedTime`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getElongation`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - Gets the elongation of the convex hull, which measures how elongated the convex hull is. Higher values indicate more...
   * - :meth:`LinearProfileStats.getEnclosingRadius`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`Fill.getEstimatedMeanRadius`
     - :class:`Fill`
     - ``float``
     - Returns the estimated mean radius of the fill, assuming a cylindric shape
   * - :meth:`FillerThread.getExitReason`
     - :class:`FillerThread`
     - ``int``
     - No description available
   * - :meth:`SearchThread.getExitReason`
     - :class:`SearchThread`
     - ``int``
     - No description available
   * - :meth:`TracerThread.getExitReason`
     - :class:`TracerThread`
     - ``int``
     - No description available
   * - :meth:`Path.getExtensionAngle3D`
     - :class:`Path`
     - ``float``
     - Returns a single angle representing the 3D extension direction. This is the angle between the path's direction vector...
   * - :meth:`Path.getExtensionAngleFromHorizontal`
     - :class:`Path`
     - ``float``
     - Returns the angle between the path's 3D direction and the horizontal axis.
   * - :meth:`Path.getExtensionAngleFromVertical`
     - :class:`Path`
     - ``float``
     - Returns the angle between the path's 3D direction and the vertical axis.
   * - :meth:`Path.getExtensionAngleXY`
     - :class:`Path`
     - ``float``
     - Returns the overall extension angle of this path in the XY plane. The angle is obtained from the slope of a linear...
   * - :meth:`Path.getExtensionAngleXZ`
     - :class:`Path`
     - ``float``
     - Returns the overall extension angle of this path in the XZ plane. The angle is obtained from the slope of a linear...
   * - :meth:`Path.getExtensionAngleZY`
     - :class:`Path`
     - ``float``
     - Returns the overall extension angle of this path in the ZY plane. The angle is obtained from the slope of a linear...
   * - :meth:`StrahlerAnalyzer.getExtensionAngles`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - Gets a map of relative extension angles for all branches in each Strahler order.
   * - :meth:`Path.getExtensionAngles3D`
     - :class:`Path`
     - ``List[float]``
     - Returns the complete 3D orientation of this path's extension direction as spherical coordinates using...
   * - :meth:`Path.getExtensionDirection3D`
     - :class:`Path`
     - ``Any``
     - Returns the 3D extension direction vector of this path using linear regression. The vector represents the overall...
   * - :meth:`Profile.getExtraMeasurement`
     - :class:`Profile`
     - ``str``
     - No description available
   * - :meth:`BiSearchNode.getF`
     - :class:`BiSearchNode`
     - ``float``
     - No description available
   * - :meth:`BiSearchNode.getFFromGoal`
     - :class:`BiSearchNode`
     - ``float``
     - No description available
   * - :meth:`BiSearchNode.getFFromStart`
     - :class:`BiSearchNode`
     - ``float``
     - No description available
   * - :meth:`AStarRefiner.getFailureReason`
     - :class:`AStarRefiner`
     - ``str``
     - Human-readable reason `call()` failed, or null if it succeeded (or hasn't run yet).
   * - :meth:`BvvUtils.getFetchersPref`
     - :class:`BvvUtils`
     - ``int``
     - No description available
   * - :meth:`NeuroMorphoLoader.getFieldValues`
     - :class:`NeuroMorphoLoader`
     - ``List[Any]``
     - Lists the values present in the database for a neuron field.
   * - :meth:`NeuroMorphoLoader.getFields`
     - :class:`NeuroMorphoLoader`
     - ``List[Any]``
     - Lists the neuron fields that can be used in queries.
   * - :meth:`ImpUtils.getFilePath`
     - :class:`ImpUtils`
     - ``str``
     - Returns the file path of an image.
   * - :meth:`FillerThread.getFill`
     - :class:`FillerThread`
     - ``Fill``
     - No description available
   * - :meth:`SNTUI.getFillManager`
     - :class:`SNTUI`
     - ``FillManagerUI``
     - Gets the Fill Manager dialog.
   * - :meth:`SNT.getFillThreshold`
     - :class:`SNT`
     - ``float``
     - No description available
   * - :meth:`SNT.getFilledBinaryImp`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getFilledDistanceImp`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getFilledImp`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getFilledLabelImp`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getFilledMeshes`
     - :class:`SNT`
     - ``Dict[str, Any]``
     - Converts the currently loaded fills to meshes, one per fill, in the spatially calibrated coordinates of the image (the...
   * - :meth:`FillConverter.getFillerStack`
     - :class:`FillConverter`
     - ``SearchImageStack``
     - Merges the input `FillerThread`s into a single `SearchImageStack`. When a filled voxel position is present in multiple...
   * - :meth:`SNT.getFilterType`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`PathManagerUI.getFilteringToolBar`
     - :class:`PathManagerUI`
     - ``Any``
     - No description available
   * - :meth:`MultiSpectralRefiner.getFinalNodeCosts`
     - :class:`MultiSpectralRefiner`
     - ``List[float]``
     - Returns the per-node cost values after refinement. Only valid after `call()` has been invoked.
   * - :meth:`MultiSpectralRefiner.getFinalPenalty`
     - :class:`MultiSpectralRefiner`
     - ``float``
     - Returns the total penalty of the path after refinement. Only valid after `call()` has been invoked.
   * - :meth:`LinearProfileStats.getFitYValues`
     - :class:`LinearProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`NormalizedProfileStats.getFitYValues`
     - :class:`NormalizedProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`PolarProfileStats.getFitYValues`
     - :class:`PolarProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`ShollStats.getFitYValues`
     - :class:`ShollStats`
     - ``List[float]``
     - No description available
   * - :meth:`Path.getFitted`
     - :class:`Path`
     - ``Path``
     - Gets the fitted version ('flavor') of this Path.
   * - :meth:`GroupedTreeStatistics.getFlowPlot`
     - :class:`GroupedTreeStatistics`
     - ``SNTChart``
     - Assembles a Flow plot (aka Sankey diagram) for the specified feature.
   * - :meth:`MultiTreeStatistics.getFlowPlot`
     - :class:`MultiTreeStatistics`
     - ``SNTChart``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getFlowPlot`
     - :class:`PathStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`TreeStatistics.getFlowPlot`
     - :class:`TreeStatistics`
     - ``SNTChart``
     - Assembles a Flow plot (aka Sankey diagram) for the specified feature.
   * - :meth:`BvvMultiSource.getFollowers`
     - :class:`BvvMultiSource`
     - ``List[Any]``
     - No description available
   * - :meth:`ImpUtils.getForegroundRect`
     - :class:`ImpUtils`
     - ``Any``
     - Returns the cropping rectangle around non-background values, considering all slices of the stack.
   * - :meth:`MultiTreeStatistics.getFractalDimension`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`Path.getFractalDimension`
     - :class:`Path`
     - ``float``
     - Gets the fractal dimension of this path.
   * - :meth:`PathStatistics.getFractalDimension`
     - :class:`PathStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeStatistics.getFractalDimension`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Gets the fractal dimension of each branch in the analyzed tree. Note that branches with less than 5 points are ignored.
   * - :meth:`ImpUtils.getFrame`
     - :class:`ImpUtils`
     - ``Any``
     - No description available
   * - :meth:`Path.getFrame`
     - :class:`Path`
     - ``int``
     - Gets the hyperstack frame position associated with this Path.
   * - :meth:`SNT.getFrame`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`SNTChart.getFrame`
     - :class:`SNTChart`
     - ``Any``
     - No description available
   * - :meth:`Viewer3D.getFrame`
     - :class:`Viewer3D`
     - ``Any``
     - Gets the frame containing this viewer, optionally controlling its visibility. Returns the AWT Frame that contains this...
   * - :meth:`GrowthAnalysisResults.getFrameInterval`
     - :class:`GrowthAnalysisResults`
     - ``float``
     - No description available
   * - :meth:`SNT.getFullImageDimensions`
     - :class:`SNT`
     - ``List[int]``
     - Returns the dimensions of the full loaded image/dataset, even while a materialized crop (see...
   * - :meth:`SNT.getFullSourceData`
     - :class:`SNT`
     - ``Any``
     - Crop-independent data of any channel, in the same grid as `getFullSourceData()`, at the current frame
   * - :meth:`SNT.getFullSourceDataAsImp`
     - :class:`SNT`
     - ``Any``
     - Crop-independent counterpart of `getLoadedDataAsImp()`: the full source data (`getFullSourceData()`) as an ImagePlus,...
   * - :meth:`BiSearchNode.getG`
     - :class:`BiSearchNode`
     - ``float``
     - No description available
   * - :meth:`BiSearchNode.getGFromGoal`
     - :class:`BiSearchNode`
     - ``float``
     - No description available
   * - :meth:`BiSearchNode.getGFromStart`
     - :class:`BiSearchNode`
     - ``float``
     - No description available
   * - :meth:`ArrayStorageBackend.getGWDT`
     - :class:`ArrayStorageBackend`
     - ``float``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getGWDT`
     - :class:`DiskBackedStorageBackend`
     - ``float``
     - No description available
   * - :meth:`SparseStorageBackend.getGWDT`
     - :class:`SparseStorageBackend`
     - ``float``
     - No description available
   * - :meth:`Bdv.getGlobalMouseCoordinates`
     - :class:`Bdv`
     - ``None``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getGlobalMouseCoordinates`
     - :class:`Bvv`
     - ``None``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`StrahlerAnalyzer.getGraph`
     - :class:`StrahlerAnalyzer`
     - ``DirectedWeightedGraph``
     - No description available
   * - :meth:`Tree.getGraph`
     - :class:`Tree`
     - ``DirectedWeightedGraph``
     - Assembles a DirectedGraph from this Tree.
   * - :meth:`TracerCanvas.getGraphics2D`
     - :class:`TracerCanvas`
     - ``Any``
     - No description available
   * - :meth:`BinaryTracer.getGraphs`
     - :class:`BinaryTracer`
     - ``List[Any]``
     - No description available
   * - :meth:`MultiTreeStatistics.getGroup`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - Gets the collection of Trees being analyzed.
   * - :meth:`GroupedTreeStatistics.getGroupStats`
     - :class:`GroupedTreeStatistics`
     - ``MultiTreeStatistics``
     - Gets the group statistics.
   * - :meth:`GroupedTreeStatistics.getGroups`
     - :class:`GroupedTreeStatistics`
     - ``List[Any]``
     - Gets the group identifiers currently queued for analysis.
   * - :meth:`DefaultSearchNode.getHandle`
     - :class:`DefaultSearchNode`
     - ``Any``
     - No description available
   * - :meth:`BiSearchNode.getHeapHandle`
     - :class:`BiSearchNode`
     - ``Any``
     - No description available
   * - :meth:`BiSearchNode.getHeapHandleFromGoal`
     - :class:`BiSearchNode`
     - ``Any``
     - No description available
   * - :meth:`BiSearchNode.getHeapHandleFromStart`
     - :class:`BiSearchNode`
     - ``Any``
     - No description available
   * - :meth:`SNTUtils.getHeapInfo`
     - :class:`SNTUtils`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeStatistics.getHeight`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getHeight`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`SNT.getHeight`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getHeight`
     - :class:`TreeStatistics`
     - ``float``
     - Returns the height of the `BoundingBox` box of the tree being measured
   * - :meth:`AllenUtils.getHemisphere`
     - :class:`AllenUtils`
     - ``str``
     - Checks the hemisphere a neuron belongs to.
   * - :meth:`PointInImage.getHemisphere`
     - :class:`PointInImage`
     - ``str``
     - No description available
   * - :meth:`SNTPoint.getHemisphere`
     - :class:`SNTPoint`
     - ``str``
     - No description available
   * - :meth:`SWCPoint.getHemisphere`
     - :class:`SWCPoint`
     - ``str``
     - No description available
   * - :meth:`SeedPoint.getHemisphere`
     - :class:`SeedPoint`
     - ``str``
     - No description available
   * - :meth:`SNT.getHeuristicType`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SeedOverlay.getHighConfidence`
     - :class:`SeedOverlay`
     - ``float``
     - No description available
   * - :meth:`StrahlerAnalyzer.getHighestBranchOrder`
     - :class:`StrahlerAnalyzer`
     - ``int``
     - No description available
   * - :meth:`AllenUtils.getHighestOntologyDepth`
     - :class:`AllenUtils`
     - ``int``
     - Gets the maximum number of ontology levels in the Allen CCF.
   * - :meth:`MultiTreeStatistics.getHighestPathOrder`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getHighestPathOrder`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getHighestPathOrder`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the highest `path order` of the analyzed tree
   * - :meth:`GroupedTreeStatistics.getHistogram`
     - :class:`GroupedTreeStatistics`
     - ``SNTChart``
     - Gets the relative frequencies histogram for a univariate measurement. The number of bins is determined using the...
   * - :meth:`MultiTreeStatistics.getHistogram`
     - :class:`MultiTreeStatistics`
     - ``SNTChart``
     - Description copied from class: `TreeStatistics`
   * - :meth:`NodeStatistics.getHistogram`
     - :class:`NodeStatistics`
     - ``SNTChart``
     - Gets the relative frequencies histogram for a univariate measurement. The number of bins is determined using the...
   * - :meth:`PathStatistics.getHistogram`
     - :class:`PathStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`RootAngleAnalyzer.getHistogram`
     - :class:`RootAngleAnalyzer`
     - ``SNTChart``
     - No description available
   * - :meth:`SNTChart.getHistogram`
     - :class:`SNTChart`
     - ``SNTChart``
     - Builds a single-series histogram from an array of values. The number of bins is chosen automatically (Freedman-Diaconis...
   * - :meth:`TreeStatistics.getHistogram`
     - :class:`TreeStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getHull`
     - :class:`ConvexHullAnalyzer`
     - ``Any``
     - Gets the convex hull object being analyzed. The hull is initialized if needed.
   * - :meth:`MouseLightLoader.getID`
     - :class:`MouseLightLoader`
     - ``str``
     - Gets the neuron ID for this loader.
   * - :meth:`Path.getID`
     - :class:`Path`
     - ``int``
     - Gets the identifier of this Path
   * - :meth:`Viewer3D.getID`
     - :class:`Viewer3D`
     - ``int``
     - Returns this Viewer's id.
   * - :meth:`MouseLightQuerier.getIDs`
     - :class:`MouseLightQuerier`
     - ``List[Any]``
     - Gets neuron IDs matching the specified collection of IDs or DOIs.
   * - :meth:`SNTChart.getImage`
     - :class:`SNTChart`
     - ``Any``
     - Gets an ImagePlus representation of the chart. Creates an ImagePlus object containing a rasterized version of the chart...
   * - :meth:`IOUtils.getImageExtensions`
     - :class:`IOUtils`
     - ``List[str]``
     - Returns the extensions (lower case, without the leading period) of the core image formats. See `IOUtils.FileType.IMAGE`
   * - :meth:`SNT.getImageFilenamePrefix`
     - :class:`SNT`
     - ``str``
     - Returns a filesystem-safe basename identifying the image currently being traced, for use as a prefix when generating...
   * - :meth:`SNTUtils.getImageJVersion`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`SNT.getImagePlus`
     - :class:`SNT`
     - ``Any``
     - Gets the Image associated with a view pane.
   * - :meth:`SNTChart.getImages`
     - :class:`SNTChart`
     - ``List[Any]``
     - No description available
   * - :meth:`Tree.getImpContainer`
     - :class:`Tree`
     - ``Any``
     - Gets an empty image capable of holding the skeletonized version of this tree.
   * - :meth:`LinearProfileStats.getIndexOfInters`
     - :class:`LinearProfileStats`
     - ``int``
     - No description available
   * - :meth:`LinearProfileStats.getIndexOfRadius`
     - :class:`LinearProfileStats`
     - ``int``
     - No description available
   * - :meth:`Path.getInitialDirection`
     - :class:`Path`
     - ``List[float]``
     - Returns a (non-normalized) direction vector from the first node to the node at index `min(maxNodes, size()-1)`. This is...
   * - :meth:`MultiSpectralRefiner.getInitialNodeCosts`
     - :class:`MultiSpectralRefiner`
     - ``List[float]``
     - Returns the per-node cost values before refinement. Only valid after `call()` has been invoked.
   * - :meth:`MultiSpectralRefiner.getInitialPenalty`
     - :class:`MultiSpectralRefiner`
     - ``float``
     - Returns the total penalty of the path before refinement. Only valid after `call()` has been invoked.
   * - :meth:`MultiTreeStatistics.getInnerBranches`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getInnerBranches`
     - :class:`PathStatistics`
     - ``List[Any]``
     - Gets the inner branches from the analyzed paths. In PathStatistics, inner branches are equivalent to primary branches.
   * - :meth:`TreeStatistics.getInnerBranches`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Retrieves the branches of highest `Strahler order` in the Tree. This typically correspond to the most 'internal'...
   * - :meth:`MultiTreeStatistics.getInnerLength`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getInnerLength`
     - :class:`PathStatistics`
     - ``float``
     - Gets the total length of inner branches. In PathStatistics, this returns the same value as `getPrimaryLength()`.
   * - :meth:`TreeStatistics.getInnerLength`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the cable length of inner branches
   * - :meth:`Bdv.getInstance`
     - :class:`Bdv`
     - ``Bdv``
     - Returns the most recently created `Bdv` instance, or `null`. Convenience accessor for scripts.
   * - :meth:`Bvv.getInstance`
     - :class:`Bvv`
     - ``Bvv``
     - Returns the most recently created `Bvv` instance, or `null` if none has been created yet. Convenience accessor for...
   * - :meth:`SNTService.getInstance`
     - :class:`SNTService`
     - ``SNT``
     - Returns a reference to the active `SNT` instance.
   * - :meth:`SNTUtils.getInstance`
     - :class:`SNTUtils`
     - ``SNT``
     - No description available
   * - :meth:`NormalizedProfileStats.getIntercept`
     - :class:`NormalizedProfileStats`
     - ``float``
     - No description available
   * - :meth:`Path.getInterpolatedPath`
     - :class:`Path`
     - ``Path``
     - Returns a new Path in which nodes have been interpolated to ensure that the distance between consecutive nodes does not...
   * - :meth:`LinearProfileStats.getIntersectingRadii`
     - :class:`LinearProfileStats`
     - ``int``
     - No description available
   * - :meth:`SNT.getIsolatedTreeID`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`ImageParser2D.getIsotropicVoxelSize`
     - :class:`ImageParser2D`
     - ``float``
     - No description available
   * - :meth:`ImageParser3D.getIsotropicVoxelSize`
     - :class:`ImageParser3D`
     - ``float``
     - No description available
   * - :meth:`Viewer2D.getJFreeChart`
     - :class:`Viewer2D`
     - ``Any``
     - Gets the current viewer as a `JFreeChart` object
   * - :meth:`MouseLightLoader.getJSON`
     - :class:`MouseLightLoader`
     - ``Any``
     - Gets all the data associated with this reconstruction as a JSON object.
   * - :meth:`PathManagerUI.getJTree`
     - :class:`PathManagerUI`
     - ``Any``
     - Gets the JTree component used to display paths.
   * - :meth:`LinearProfileStats.getKurtosis`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`ShollOverlay.getLUTs`
     - :class:`ShollOverlay`
     - ``Set[Any]``
     - No description available
   * - :meth:`Annotation3D.getLabel`
     - :class:`Annotation3D`
     - ``str``
     - Gets the annotation label
   * - :meth:`DirectedWeightedSubgraph.getLabel`
     - :class:`DirectedWeightedSubgraph`
     - ``str``
     - No description available
   * - :meth:`Tree.getLabel`
     - :class:`Tree`
     - ``str``
     - Returns the identifying label of this tree. When importing files, the label typically defaults to the imported filename,
   * - :meth:`TracerCanvas.getLabelForegroundColor`
     - :class:`TracerCanvas`
     - ``Any``
     - No description available
   * - :meth:`TreeParser.getLabelsImage`
     - :class:`TreeParser`
     - ``Any``
     - No description available
   * - :meth:`PersistenceAnalyzer.getLandscape`
     - :class:`PersistenceAnalyzer`
     - ``List[float]``
     - Gets the persistence landscape as a vectorized representation. Persistence landscapes transform persistence diagrams...
   * - :meth:`SNTUtils.getLastElement`
     - :class:`SNTUtils`
     - ``str``
     - Extracts the last path/URL element (typically a filename) from a file path, URL, or cloud-storage link, e.g.,...
   * - :meth:`BookmarkManager.getLastPosition`
     - :class:`BookmarkManager`
     - ``SNTPoint``
     - Returns the position of the most recently added bookmark/marker, in spatially calibrated ("world") coordinates...
   * - :meth:`SNT.getLastTracedPath`
     - :class:`SNT`
     - ``Path``
     - Returns the path most recently traced interactively in this session, as opposed to paths loaded from file or created by...
   * - :meth:`TreeToRaster.getLateralRes`
     - :class:`TreeToRaster`
     - ``float``
     - Gets the lateral (x, y) voxel size.
   * - :meth:`BvvMultiSource.getLeader`
     - :class:`BvvMultiSource`
     - ``Any``
     - No description available
   * - :meth:`BvvMultiSource.getLeaderTransform`
     - :class:`BvvMultiSource`
     - ``None``
     - Returns a copy of the most recently cached leader fixed transform.
   * - :meth:`Path.getLength`
     - :class:`Path`
     - ``float``
     - Gets the length of this Path
   * - :meth:`StrahlerAnalyzer.getLengths`
     - :class:`StrahlerAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`ShollAnalyzer.getLinearStats`
     - :class:`ShollAnalyzer`
     - ``LinearProfileStats``
     - Gets the `LinearProfileStats` associated with this analyzer. By default, it is set to determine the polynomial of...
   * - :meth:`PlausibilityMonitor.getLiveCheck`
     - :class:`PlausibilityMonitor`
     - ``Any``
     - No description available
   * - :meth:`PlausibilityMonitor.getLiveChecks`
     - :class:`PlausibilityMonitor`
     - ``List[Any]``
     - No description available
   * - :meth:`SNT.getLoadedData`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getLoadedDataAsImg`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getLoadedDataAsImp`
     - :class:`SNT`
     - ``Any``
     - Retrieves the pixel data of the main image currently loaded in memory as an ImagePlus object. Returned image is always...
   * - :meth:`PathAndFillManager.getLoadedFills`
     - :class:`PathAndFillManager`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`SNT.getLoadedIterable`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`OBJMesh.getLocalDirection`
     - :class:`OBJMesh`
     - ``List[float]``
     - Computes the local direction of the mesh at a specific point using nearest neighbor analysis. This method finds the...
   * - :meth:`ImgUtils.getLocalOmeZarrDir`
     - :class:`ImgUtils`
     - ``str``
     - Resolves a path to a local OME-Zarr (OME-NGFF v0.5) container directory. Accepts the directory itself or its...
   * - :meth:`DirectedWeightedGraph.getLongestPath`
     - :class:`DirectedWeightedGraph`
     - ``Path``
     - No description available
   * - :meth:`DirectedWeightedGraph.getLongestPathVertices`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`SNTPrefs.getLookAndFeel`
     - :class:`SNTPrefs`
     - ``str``
     - Gets the current look and feel preference.
   * - :meth:`SeedOverlay.getLowConfidence`
     - :class:`SeedOverlay`
     - ``float``
     - No description available
   * - :meth:`ImpUtils.getMIP`
     - :class:`ImpUtils`
     - ``Any``
     - No description available
   * - :meth:`ImpUtils.getMagnification`
     - :class:`ImpUtils`
     - ``float``
     - No description available
   * - :meth:`Viewer3D.getManagerPanel`
     - :class:`Viewer3D`
     - ``Any``
     - Returns a reference to control panel.
   * - :meth:`Bdv.getMarkMode`
     - :class:`Bdv`
     - ``Any``
     - No description available
   * - :meth:`Bvv.getMarkMode`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`NeurolucidaImporter.getMarkerColors`
     - :class:`NeurolucidaImporter`
     - ``List[Any]``
     - Returns the colors for each parsed marker, in the same order as `getMarkerPoints()`.
   * - :meth:`NeurolucidaImporter.getMarkerLabels`
     - :class:`NeurolucidaImporter`
     - ``List[Any]``
     - Returns the labels for each parsed marker, in the same order as `getMarkerPoints()`.
   * - :meth:`Bdv.getMarkerManager`
     - :class:`Bdv`
     - ``BookmarkManager``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getMarkerManager`
     - :class:`Bvv`
     - ``BookmarkManager``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`NeurolucidaImporter.getMarkerPoints`
     - :class:`NeurolucidaImporter`
     - ``List[Any]``
     - Returns the marker centroids parsed from `` elements. Each entry is a `double[3]` array of {x, y, z} coordinates in the...
   * - :meth:`ImageParser2D.getMask`
     - :class:`ImageParser2D`
     - ``Any``
     - No description available
   * - :meth:`ImageParser3D.getMask`
     - :class:`ImageParser3D`
     - ``Any``
     - No description available
   * - :meth:`ImageParser2D.getMaskProcessor`
     - :class:`ImageParser2D`
     - ``Any``
     - No description available
   * - :meth:`ImageParser3D.getMaskProcessor`
     - :class:`ImageParser3D`
     - ``Any``
     - No description available
   * - :meth:`SNT.getMaterializationMemoryBudget`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`SNT.getMaterializedCropChannel`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`SNT.getMaterializedCropFrame`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`SNT.getMaterializedCropWorldBounds`
     - :class:`SNT`
     - ``BoundingBox``
     - No description available
   * - :meth:`PolarProfileStats.getMatrix`
     - :class:`PolarProfileStats`
     - ``List[List[float]]``
     - No description available
   * - :meth:`LinearProfileStats.getMax`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`LinearProfileStats.getMaxEvaluations`
     - :class:`LinearProfileStats`
     - ``int``
     - No description available
   * - :meth:`ArrayStorageBackend.getMaxGWDT`
     - :class:`ArrayStorageBackend`
     - ``float``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getMaxGWDT`
     - :class:`DiskBackedStorageBackend`
     - ``float``
     - No description available
   * - :meth:`SparseStorageBackend.getMaxGWDT`
     - :class:`SparseStorageBackend`
     - ``float``
     - No description available
   * - :meth:`DiskBackedGWDTTracer.getMaxGapVoxels`
     - :class:`DiskBackedGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`GWDTTracer.getMaxGapVoxels`
     - :class:`GWDTTracer`
     - ``int``
     - No description available
   * - :meth:`SparseGWDTTracer.getMaxGapVoxels`
     - :class:`SparseGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`AnnotationGraph.getMaxOntologyDepth`
     - :class:`AnnotationGraph`
     - ``int``
     - No description available
   * - :meth:`TreeUtils.getMaxOrder`
     - :class:`TreeUtils`
     - ``int``
     - Returns the maximum path order in the connected tree containing the given path. Higher values indicate deeper/more...
   * - :meth:`LinearProfileStats.getMaxima`
     - :class:`LinearProfileStats`
     - ``List[Any]``
     - No description available
   * - :meth:`ShollAnalyzer.getMaximaRadii`
     - :class:`ShollAnalyzer`
     - ``List[Any]``
     - No description available
   * - :meth:`LinearProfileStats.getMean`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getMeanContraction`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getMeanIntensity`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getMeanRadius`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`Path.getMeanRadius`
     - :class:`Path`
     - ``float``
     - Gets the path mean radius.
   * - :meth:`LinearProfileStats.getMeanValueOfPolynomialFit`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`MultiTreeColorMapper.getMeasurement`
     - :class:`MultiTreeColorMapper`
     - ``str``
     - Description copied from class: `ColorMapper`
   * - :meth:`NodeColorMapper.getMeasurement`
     - :class:`NodeColorMapper`
     - ``str``
     - Description copied from class: `ColorMapper`
   * - :meth:`TreeColorMapper.getMeasurement`
     - :class:`TreeColorMapper`
     - ``str``
     - Description copied from class: `ColorMapper`
   * - :meth:`Viewer2D.getMeasurement`
     - :class:`Viewer2D`
     - ``str``
     - No description available
   * - :meth:`MultiTreeColorMapper.getMeasurementLabel`
     - :class:`MultiTreeColorMapper`
     - ``str``
     - No description available
   * - :meth:`NodeColorMapper.getMeasurementLabel`
     - :class:`NodeColorMapper`
     - ``str``
     - No description available
   * - :meth:`TreeColorMapper.getMeasurementLabel`
     - :class:`TreeColorMapper`
     - ``str``
     - No description available
   * - :meth:`Viewer2D.getMeasurementLabel`
     - :class:`Viewer2D`
     - ``str``
     - No description available
   * - :meth:`LinearProfileStats.getMedian`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`AllenCompartment.getMesh`
     - :class:`AllenCompartment`
     - ``OBJMesh``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`ConvexHull3D.getMesh`
     - :class:`ConvexHull3D`
     - ``Any``
     - No description available
   * - :meth:`InsectBrainCompartment.getMesh`
     - :class:`InsectBrainCompartment`
     - ``OBJMesh``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`VFBUtils.getMesh`
     - :class:`VFBUtils`
     - ``OBJMesh``
     - Retrieves the mesh associated with the specified VFB id.
   * - :meth:`Viewer3D.getMesh`
     - :class:`Viewer3D`
     - ``OBJMesh``
     - Gets the mesh associated with the specified label.
   * - :meth:`Viewer3D.getMeshShadingMode`
     - :class:`Viewer3D`
     - ``int``
     - Returns the current mesh shading mode.
   * - :meth:`InsectBrainLoader.getMeshes`
     - :class:`InsectBrainLoader`
     - ``List[Any]``
     - Gets the 3D meshes associated with this neuron's brain compartments.
   * - :meth:`Viewer3D.getMeshes`
     - :class:`Viewer3D`
     - ``List[Any]``
     - Returns all meshes added to this viewer.
   * - :meth:`NormalizedProfileStats.getMethod`
     - :class:`NormalizedProfileStats`
     - ``int``
     - No description available
   * - :meth:`NormalizedProfileStats.getMethodDescription`
     - :class:`NormalizedProfileStats`
     - ``str``
     - No description available
   * - :meth:`NormalizedProfileStats.getMethodFlag`
     - :class:`NormalizedProfileStats`
     - ``int``
     - No description available
   * - :meth:`AnnotationGraph.getMetric`
     - :class:`AnnotationGraph`
     - ``str``
     - No description available
   * - :meth:`Fill.getMetric`
     - :class:`Fill`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeStatistics.getMetric`
     - :class:`MultiTreeStatistics`
     - ``Union[int, float]``
     - No description available
   * - :meth:`PathStatistics.getMetric`
     - :class:`PathStatistics`
     - ``Union[int, float]``
     - Gets a specific metric value for an individual path. This method provides direct access to morphometric properties of...
   * - :meth:`TreeStatistics.getMetric`
     - :class:`TreeStatistics`
     - ``Union[int, float]``
     - Computes the specified metric.
   * - :meth:`AnnotationGraph.getMetrics`
     - :class:`AnnotationGraph`
     - ``List[str]``
     - No description available
   * - :meth:`MultiTreeColorMapper.getMetrics`
     - :class:`MultiTreeColorMapper`
     - ``List[Any]``
     - Gets the list of supported mapping metrics.
   * - :meth:`MultiTreeStatistics.getMetrics`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - Gets the list of metrics supported by MultiTreeStatistics. Returns all the metrics that can be computed for groups of...
   * - :meth:`NodeColorMapper.getMetrics`
     - :class:`NodeColorMapper`
     - ``List[Any]``
     - Gets the list of supported mapping metrics.
   * - :meth:`NodeStatistics.getMetrics`
     - :class:`NodeStatistics`
     - ``List[Any]``
     - Gets the list of supported metrics.
   * - :meth:`PathStatistics.getMetrics`
     - :class:`PathStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`ShollAnalyzer.getMetrics`
     - :class:`ShollAnalyzer`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeColorMapper.getMetrics`
     - :class:`TreeColorMapper`
     - ``List[Any]``
     - Gets the list of supported mapping metrics.
   * - :meth:`Viewer2D.getMetrics`
     - :class:`Viewer2D`
     - ``List[Any]``
     - No description available
   * - :meth:`LinearProfileStats.getMin`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getMinBranchIntensityLength`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`ImpUtils.getMinMax`
     - :class:`ImpUtils`
     - ``List[float]``
     - No description available
   * - :meth:`MultiTreeColorMapper.getMinMax`
     - :class:`MultiTreeColorMapper`
     - ``List[float]``
     - No description available
   * - :meth:`NodeColorMapper.getMinMax`
     - :class:`NodeColorMapper`
     - ``List[float]``
     - Description copied from class: `ColorMapper`
   * - :meth:`TreeColorMapper.getMinMax`
     - :class:`TreeColorMapper`
     - ``List[float]``
     - No description available
   * - :meth:`Viewer2D.getMinMax`
     - :class:`Viewer2D`
     - ``List[float]``
     - No description available
   * - :meth:`DiskBackedGWDTTracer.getMinSomaDistance`
     - :class:`DiskBackedGWDTTracer`
     - ``float``
     - No description available
   * - :meth:`GWDTTracer.getMinSomaDistance`
     - :class:`GWDTTracer`
     - ``float``
     - No description available
   * - :meth:`SparseGWDTTracer.getMinSomaDistance`
     - :class:`SparseGWDTTracer`
     - ``float``
     - No description available
   * - :meth:`Path.getMinimumSeparation`
     - :class:`Path`
     - ``float``
     - No description available
   * - :meth:`SNT.getMinimumSeparation`
     - :class:`SNT`
     - ``float``
     - No description available
   * - :meth:`NeuroMorphoLoader.getMorphometry`
     - :class:`NeuroMorphoLoader`
     - ``Any``
     - Gets the morphometry of a neuron as computed by NeuroMorpho.org.
   * - :meth:`PathProfiler.getMultiFrameProfile`
     - :class:`PathProfiler`
     - ``List[List[float]]``
     - Builds a multi-frame intensity profile matrix from a list of matched paths (one per time frame, ordered by frame...
   * - :meth:`Bvv.getMultiSources`
     - :class:`Bvv`
     - ``List[Any]``
     - Returns all `BvvMultiSource` groups currently managed by this viewer. This includes multichannel images and any grouped...
   * - :meth:`MultiTreeColorMapper.getMultiViewer`
     - :class:`MultiTreeColorMapper`
     - ``MultiViewer2D``
     - Description copied from class: `TreeColorMapper`
   * - :meth:`TreeColorMapper.getMultiViewer`
     - :class:`TreeColorMapper`
     - ``MultiViewer2D``
     - Assembles a `Multi-pane viewer` using all the Trees mapped so far.
   * - :meth:`Viewer2D.getMultiViewer`
     - :class:`Viewer2D`
     - ``MultiViewer2D``
     - No description available
   * - :meth:`GroupedTreeStatistics.getN`
     - :class:`GroupedTreeStatistics`
     - ``int``
     - Gets the number of Trees in a specified group.
   * - :meth:`PolarProfileStats.getN`
     - :class:`PolarProfileStats`
     - ``int``
     - No description available
   * - :meth:`ShollStats.getN`
     - :class:`ShollStats`
     - ``int``
     - No description available
   * - :meth:`MultiTreeStatistics.getNBranchPoints`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getNBranchPoints`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getNBranchPoints`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the number of branch points in the analyzed tree associated with the specified annotation.
   * - :meth:`MultiTreeStatistics.getNBranchPointsNorm`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getNBranchPointsNorm`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getNBranchPointsNorm`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the percentage of branch points in the analyzed tree associated with the specified annotation
   * - :meth:`MultiTreeStatistics.getNBranches`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getNBranches`
     - :class:`PathStatistics`
     - ``int``
     - Gets the number of branches (paths) being analyzed. Returns the total count of paths in this PathStatistics instance.
   * - :meth:`TreeStatistics.getNBranches`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the number of branches in the analyzed tree.
   * - :meth:`MultiTreeStatistics.getNNodes`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getNNodes`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getNNodes`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the number of nodes in the analyzed tree.
   * - :meth:`MultiTreeStatistics.getNPaths`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getNPaths`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getNPaths`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the no. of parsed paths.
   * - :meth:`DiskBackedGWDTTracer.getNSomas`
     - :class:`DiskBackedGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`GWDTTracer.getNSomas`
     - :class:`GWDTTracer`
     - ``int``
     - No description available
   * - :meth:`SparseGWDTTracer.getNSomas`
     - :class:`SparseGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`MultiTreeStatistics.getNTips`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getNTips`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getNTips`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the number of end points in the analyzed tree associated with the specified annotation.
   * - :meth:`MultiTreeStatistics.getNTipsNorm`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getNTipsNorm`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getNTipsNorm`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the percentage of end points in the analyzed tree associated with the specified annotation
   * - :meth:`MultiTreeColorMapper.getNaNColor`
     - :class:`MultiTreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`NodeColorMapper.getNaNColor`
     - :class:`NodeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`TreeColorMapper.getNaNColor`
     - :class:`TreeColorMapper`
     - ``Any``
     - No description available
   * - :meth:`Viewer2D.getNaNColor`
     - :class:`Viewer2D`
     - ``Any``
     - No description available
   * - :meth:`Path.getName`
     - :class:`Path`
     - ``str``
     - Gets this Path's name.
   * - :meth:`PathManagerUI.getNavigationToolBar`
     - :class:`PathManagerUI`
     - ``Any``
     - No description available
   * - :meth:`GrowthAnalysisResults.getNeuriteCount`
     - :class:`GrowthAnalysisResults`
     - ``int``
     - No description available
   * - :meth:`GrowthAnalysisResults.getNeuriteGrowthData`
     - :class:`GrowthAnalysisResults`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`GrowthAnalysisResults.getNeuritePhases`
     - :class:`GrowthAnalysisResults`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`GrowthAnalysisResults.getNeuritesByPattern`
     - :class:`GrowthAnalysisResults`
     - ``List[Any]``
     - No description available
   * - :meth:`MouseLightLoader.getNeuronCount`
     - :class:`MouseLightLoader`
     - ``int``
     - Gets the number of cells publicly available in the MouseLight database.
   * - :meth:`MouseLightQuerier.getNeuronCount`
     - :class:`MouseLightQuerier`
     - ``int``
     - Gets the number of cells publicly available in the MouseLight database.
   * - :meth:`InsectBrainLoader.getNeuronInfo`
     - :class:`InsectBrainLoader`
     - ``Any``
     - No description available
   * - :meth:`NeuroMorphoLoader.getNeuronInfo`
     - :class:`NeuroMorphoLoader`
     - ``Any``
     - Gets the metadata of a neuron.
   * - :meth:`NeuroMorphoLoader.getNeuronNames`
     - :class:`NeuroMorphoLoader`
     - ``List[Any]``
     - Same as `getNeuronNames(Map)`, but stops after retrieving the specified number of names.
   * - :meth:`SNTPrefs.getNextImgExtensions`
     - :class:`SNTPrefs`
     - ``List[Any]``
     - Returns the list of filename suffixes used to identify images when navigating to the next/previous image in a folder...
   * - :meth:`SWCPoint.getNextPoints`
     - :class:`SWCPoint`
     - ``List[Any]``
     - Returns the list holding the subsequent nodes in the reconstructed structure after this one.
   * - :meth:`MultiTreeStatistics.getNoSpinesOrVaricosities`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getNoSpinesOrVaricosities`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getNoSpinesOrVaricosities`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the number of spines/varicosities that have been (manually) assigned to tree being analyzed.
   * - :meth:`Path.getNode`
     - :class:`Path`
     - ``Any``
     - No description available
   * - :meth:`Path.getNodeAnnotation`
     - :class:`Path`
     - ``Any``
     - Returns the neuropil annotation associated with this node.
   * - :meth:`Path.getNodeColor`
     - :class:`Path`
     - ``Any``
     - Gets the node color.
   * - :meth:`Path.getNodeColors`
     - :class:`Path`
     - ``List[Any]``
     - Gets the node colors.
   * - :meth:`AutoTraceConfig.getNodeCount`
     - :class:`AutoTraceConfig`
     - ``int``
     - No description available
   * - :meth:`SNT.getNodeEditor`
     - :class:`SNT`
     - ``Any``
     - Returns the node editor shared by all front-ends of this instance (tracing canvas, Bdv and Bvv). It holds the path...
   * - :meth:`Path.getNodeHemisphereFlag`
     - :class:`Path`
     - ``str``
     - Returns the hemisphere flag associated with this node.
   * - :meth:`Path.getNodeIndex`
     - :class:`Path`
     - ``int``
     - Gets the first node index associated with the specified image coordinates. Returns -1 if no such node was found.
   * - :meth:`Fill.getNodeList`
     - :class:`Fill`
     - ``List[Any]``
     - Returns the list of nodes in the filled structure.
   * - :meth:`Path.getNodeRadius`
     - :class:`Path`
     - ``float``
     - Gets the radius of the specified node.
   * - :meth:`DirectedWeightedGraph.getNodeStatistics`
     - :class:`DirectedWeightedGraph`
     - ``NodeStatistics``
     - No description available
   * - :meth:`DirectedWeightedSubgraph.getNodeStatistics`
     - :class:`DirectedWeightedSubgraph`
     - ``NodeStatistics``
     - No description available
   * - :meth:`MultiTreeStatistics.getNodeStatistics`
     - :class:`MultiTreeStatistics`
     - ``NodeStatistics``
     - No description available
   * - :meth:`PathStatistics.getNodeStatistics`
     - :class:`PathStatistics`
     - ``NodeStatistics``
     - No description available
   * - :meth:`TreeStatistics.getNodeStatistics`
     - :class:`TreeStatistics`
     - ``NodeStatistics``
     - Convenience method to initialize a `NodeStatistics` from a subset of the nodes of the Tree being analyzed.
   * - :meth:`Path.getNodeTangent`
     - :class:`Path`
     - ``List[float]``
     - Gets the tangent vector of a specific node.
   * - :meth:`Path.getNodeValue`
     - :class:`Path`
     - ``float``
     - Returns the "value" property of this node.
   * - :meth:`MouseLightLoader.getNodes`
     - :class:`MouseLightLoader`
     - ``Set[Any]``
     - Script-friendly method to extract the nodes of a cellular compartment.
   * - :meth:`NodeColorMapper.getNodes`
     - :class:`NodeColorMapper`
     - ``List[Any]``
     - Gets the collection of nodes being mapped.
   * - :meth:`Path.getNodes`
     - :class:`Path`
     - ``List[Any]``
     - Gets all nodes as a list.
   * - :meth:`Tree.getNodes`
     - :class:`Tree`
     - ``List[Any]``
     - Gets all the nodes (path points) forming this tree.
   * - :meth:`BiSearch.getNodesAsImage`
     - :class:`BiSearch`
     - ``SearchImageStack``
     - No description available
   * - :meth:`FillerThread.getNodesAsImage`
     - :class:`FillerThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`FillerThread.getNodesAsImageFromGoal`
     - :class:`FillerThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`SearchThread.getNodesAsImageFromGoal`
     - :class:`SearchThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`TracerThread.getNodesAsImageFromGoal`
     - :class:`TracerThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`FillerThread.getNodesAsImageFromStart`
     - :class:`FillerThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`SearchThread.getNodesAsImageFromStart`
     - :class:`SearchThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`TracerThread.getNodesAsImageFromStart`
     - :class:`TracerThread`
     - ``SearchImageStack``
     - No description available
   * - :meth:`Tree.getNodesAsSWCPoints`
     - :class:`Tree`
     - ``List[Any]``
     - No description available
   * - :meth:`NodeColorMapper.getNodesByColor`
     - :class:`NodeColorMapper`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`Tree.getNodesCount`
     - :class:`Tree`
     - ``int``
     - Gets the total number of nodes across all paths in this Tree.
   * - :meth:`DirectedWeightedGraph.getNodesFromLeavesToRoot`
     - :class:`DirectedWeightedGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`DirectedWeightedGraph.getNodesFromRootToLeaves`
     - :class:`DirectedWeightedGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`ImpUtils.getNonSNTOpenImages`
     - :class:`ImpUtils`
     - ``List[Any]``
     - Returns all currently open images in ImageJ that were not created by SNT.
   * - :meth:`ShollAnalyzer.getNormStats`
     - :class:`ShollAnalyzer`
     - ``NormalizedProfileStats``
     - Gets the `NormalizedProfileStats` associated with this analyzer. By default it is set to determine the regression...
   * - :meth:`NormalizedProfileStats.getNormalizer`
     - :class:`NormalizedProfileStats`
     - ``int``
     - No description available
   * - :meth:`NormalizedProfileStats.getNormalizerDescription`
     - :class:`NormalizedProfileStats`
     - ``str``
     - No description available
   * - :meth:`NormalizedProfileStats.getNormalizerFlag`
     - :class:`NormalizedProfileStats`
     - ``int``
     - No description available
   * - :meth:`SNTUI.getNotesPane`
     - :class:`SNTUI`
     - ``Any``
     - Gets the Bookmark Manager pane.
   * - :meth:`Bdv.getNumResolutionLevels`
     - :class:`Bdv`
     - ``int``
     - No description available
   * - :meth:`Bvv.getNumResolutionLevels`
     - :class:`Bvv`
     - ``int``
     - No description available
   * - :meth:`OBJMesh.getObj`
     - :class:`OBJMesh`
     - ``Any``
     - Returns the `OBJFile` associated with this mesh
   * - :meth:`ImgUtils.getOmeZarrCalibration`
     - :class:`ImgUtils`
     - ``Any``
     - Reads the spatial calibration from the root metadata of a local OME-Zarr (OME-NGFF v0.5) container
   * - :meth:`AllenUtils.getOntologies`
     - :class:`AllenUtils`
     - ``List[Any]``
     - Gets a flat (non-hierarchical) list of all the compartments of the specified ontology depth.
   * - :meth:`AllenCompartment.getOntologyDepth`
     - :class:`AllenCompartment`
     - ``int``
     - Gets the ontology depth of this compartment.
   * - :meth:`InsectBrainCompartment.getOntologyDepth`
     - :class:`InsectBrainCompartment`
     - ``int``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`SNTUI.getOpenBigViewers`
     - :class:`SNTUI`
     - ``List[Any]``
     - No description available
   * - :meth:`ImpUtils.getOpenImages`
     - :class:`ImpUtils`
     - ``List[Any]``
     - Returns all currently open images in ImageJ's `WindowManager`.
   * - :meth:`Bvv.getOptions`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`SNTService.getOrCreateSciViewSNT`
     - :class:`SNTService`
     - ``Any``
     - No description available
   * - :meth:`SNTUI.getOrPromptForWorkspace`
     - :class:`SNTUI`
     - ``str``
     - Returns the workspace directory, prompting user to create it if it doesn't exist.
   * - :meth:`Path.getOrder`
     - :class:`Path`
     - ``int``
     - Gets the "bifurcation" (branching) order of this Path. If registered in the GUI, this would correspond to the level of...
   * - :meth:`PolarProfileStats.getOrientationDistributionCoherence`
     - :class:`PolarProfileStats`
     - ``float``
     - No description available
   * - :meth:`ImgUtils.getOrigin`
     - :class:`ImgUtils`
     - ``float``
     - Get the origin offset for a specific axis from an ImgPlus.
   * - :meth:`ImgUtils.getOrigins`
     - :class:`ImgUtils`
     - ``List[float]``
     - Get the origin offsets as {xOrigin, yOrigin, zOrigin} from an ImgPlus.
   * - :meth:`PathAndFillManager.getOrphanedFittedPaths`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - Returns the "orphaned" fitted paths currently registered with this manager: fitted-version paths...
   * - :meth:`ShollOverlay.getOverlay`
     - :class:`ShollOverlay`
     - ``Any``
     - No description available
   * - :meth:`SNTChart.getPaintScaleLegend`
     - :class:`SNTChart`
     - ``Any``
     - No description available
   * - :meth:`CurationManager.getPanel`
     - :class:`CurationManager`
     - ``Any``
     - Builds and returns the panel to be added as a tab in SNTUI.
   * - :meth:`AllenCompartment.getParent`
     - :class:`AllenCompartment`
     - ``AllenCompartment``
     - Gets the parent of this compartment.
   * - :meth:`ArrayStorageBackend.getParent`
     - :class:`ArrayStorageBackend`
     - ``int``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getParent`
     - :class:`DiskBackedStorageBackend`
     - ``int``
     - No description available
   * - :meth:`InsectBrainCompartment.getParent`
     - :class:`InsectBrainCompartment`
     - ``Any``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`SparseStorageBackend.getParent`
     - :class:`SparseStorageBackend`
     - ``int``
     - No description available
   * - :meth:`Path.getParentPath`
     - :class:`Path`
     - ``Path``
     - Gets the parent path that this path branches from. Returns the path from which this path originates as a branch. For...
   * - :meth:`MultiTreeStatistics.getParsedTree`
     - :class:`MultiTreeStatistics`
     - ``Tree``
     - No description available
   * - :meth:`PathStatistics.getParsedTree`
     - :class:`PathStatistics`
     - ``Tree``
     - No description available
   * - :meth:`TreeStatistics.getParsedTree`
     - :class:`TreeStatistics`
     - ``Tree``
     - Returns the set of parsed Paths.
   * - :meth:`NeuroMorphoLoader.getPartition`
     - :class:`NeuroMorphoLoader`
     - ``Dict[str, Any]``
     - Counts neurons per value of a neuron field.
   * - :meth:`MultiTreeStatistics.getPartitionAsymmetry`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`PathStatistics.getPartitionAsymmetry`
     - :class:`PathStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeStatistics.getPartitionAsymmetry`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Gets the partition asymmetry at each bifurcation point in the analyzed tree. Note that branch points with more than 2...
   * - :meth:`AStarRefiner.getPath`
     - :class:`AStarRefiner`
     - ``Path``
     - Returns the original path being re-traced.
   * - :meth:`PathAndFillManager.getPath`
     - :class:`PathAndFillManager`
     - ``Path``
     - Returns the Path at the specified position in the PathAndFillManager list.
   * - :meth:`PathFitter.getPath`
     - :class:`PathFitter`
     - ``Path``
     - No description available
   * - :meth:`PointInImage.getPath`
     - :class:`PointInImage`
     - ``Path``
     - Returns the Path associated with this node (if any)
   * - :meth:`SWCPoint.getPath`
     - :class:`SWCPoint`
     - ``Path``
     - No description available
   * - :meth:`PathManagerUI.getPathAndFillManager`
     - :class:`PathManagerUI`
     - ``PathAndFillManager``
     - Gets the PathAndFillManager instance.
   * - :meth:`SNT.getPathAndFillManager`
     - :class:`SNT`
     - ``PathAndFillManager``
     - No description available
   * - :meth:`SNTService.getPathAndFillManager`
     - :class:`SNTService`
     - ``PathAndFillManager``
     - Returns the `PathAndFillManager` associated with the current SNT instance.
   * - :meth:`AutoTraceConfig.getPathCount`
     - :class:`AutoTraceConfig`
     - ``int``
     - No description available
   * - :meth:`PathAndFillManager.getPathFromID`
     - :class:`PathAndFillManager`
     - ``Path``
     - Returns the Path with the specified id.
   * - :meth:`PathAndFillManager.getPathFromName`
     - :class:`PathAndFillManager`
     - ``Path``
     - Returns the Path with the specified name.
   * - :meth:`SNTUI.getPathManager`
     - :class:`SNTUI`
     - ``PathManagerUI``
     - Gets the Path Manager dialog.
   * - :meth:`PathAndFillManager.getPaths`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - Returns the "main" paths managed by this PathAndFillManager. This is a convenience method that excludes: - Null entries...
   * - :meth:`SNTService.getPaths`
     - :class:`SNTService`
     - ``List[Any]``
     - Gets the paths currently listed in the Path Manager
   * - :meth:`PathAndFillManager.getPathsFiltered`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - Returns the 'de facto' Paths (excluding null or fitted versions). he returned list is a snapshot safe for iteration...
   * - :meth:`PathAndFillManager.getPathsInROI`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - No description available
   * - :meth:`PathAndFillManager.getPathsStructured`
     - :class:`PathAndFillManager`
     - ``List[Path]``
     - No description available
   * - :meth:`PathAndFillManager.getPhantomFittedPaths`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - Returns "phantom" fitted paths: registered paths that look like ordinary, standalone paths but are actually the fitted...
   * - :meth:`GrowthAnalysisResults.getPhaseDistribution`
     - :class:`GrowthAnalysisResults`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`GrowthAnalysisResults.getPhaseDistributionForVisualization`
     - :class:`GrowthAnalysisResults`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`GrowthAnalysisResults.getPhasePercentage`
     - :class:`GrowthAnalysisResults`
     - ``float``
     - No description available
   * - :meth:`GrowthAnalyzer.getPhaseSensitivity`
     - :class:`GrowthAnalyzer`
     - ``float``
     - No description available
   * - :meth:`Bdv.getPhysicalUnit`
     - :class:`Bdv`
     - ``str``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getPhysicalUnit`
     - :class:`Bvv`
     - ``str``
     - Resolves the physical unit string for the currently loaded volume.
   * - :meth:`SNT.getPixelDepth`
     - :class:`SNT`
     - ``float``
     - No description available
   * - :meth:`SNT.getPixelHeight`
     - :class:`SNT`
     - ``float``
     - No description available
   * - :meth:`BookmarkManager.getPixelPositions`
     - :class:`BookmarkManager`
     - ``List[Any]``
     - Returns bookmark/marker positions in **pixel/voxel** coordinates, converted from this manager's canonical...
   * - :meth:`SNT.getPixelWidth`
     - :class:`SNT`
     - ``float``
     - No description available
   * - :meth:`TracerCanvas.getPlane`
     - :class:`TracerCanvas`
     - ``int``
     - Returns the MultiDThreePanes plane associated with this canvas.
   * - :meth:`SNTUI.getPlausibilityMonitor`
     - :class:`SNTUI`
     - ``PlausibilityMonitor``
     - Returns the plausibility monitor used by the Curation Manager (Curation Assistant).
   * - :meth:`NodeProfiler.getPlot`
     - :class:`NodeProfiler`
     - ``Any``
     - No description available
   * - :meth:`PathProfiler.getPlot`
     - :class:`PathProfiler`
     - ``Any``
     - Gets the plot profile as an ImageJ plot (all channels included).
   * - :meth:`PolarProfileStats.getPlot`
     - :class:`PolarProfileStats`
     - ``SNTChart``
     - No description available
   * - :meth:`Viewer2D.getPlot`
     - :class:`Viewer2D`
     - ``Any``
     - Gets the current plot as a `XYPlot` object
   * - :meth:`PathAndFillManager.getPlugin`
     - :class:`PathAndFillManager`
     - ``SNT``
     - Gets the SNT instance.
   * - :meth:`Path.getPointInCanvas`
     - :class:`Path`
     - ``Any``
     - No description available
   * - :meth:`GroupedTreeStatistics.getPolarHistogram`
     - :class:`GroupedTreeStatistics`
     - ``SNTChart``
     - Gets the relative frequencies histogram for a univariate measurement as a polar (rose) plot assuming a data range...
   * - :meth:`MultiTreeStatistics.getPolarHistogram`
     - :class:`MultiTreeStatistics`
     - ``SNTChart``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getPolarHistogram`
     - :class:`PathStatistics`
     - ``SNTChart``
     - No description available
   * - :meth:`SNTChart.getPolarHistogram`
     - :class:`SNTChart`
     - ``SNTChart``
     - Builds a single-series polar histogram from an array of values. The number of bins is chosen automatically...
   * - :meth:`TreeStatistics.getPolarHistogram`
     - :class:`TreeStatistics`
     - ``SNTChart``
     - Assembles a polar histogram for the specified metric (assumed to be an angular measurements (e.g., branch angles, path...
   * - :meth:`ConvexHull2D.getPolygon`
     - :class:`ConvexHull2D`
     - ``Any``
     - No description available
   * - :meth:`LinearProfileStats.getPolygonCentroid`
     - :class:`LinearProfileStats`
     - ``Any``
     - No description available
   * - :meth:`LinearProfileStats.getPolynomial`
     - :class:`LinearProfileStats`
     - ``Any``
     - No description available
   * - :meth:`LinearProfileStats.getPolynomialAsString`
     - :class:`LinearProfileStats`
     - ``str``
     - No description available
   * - :meth:`LinearProfileStats.getPolynomialDegree`
     - :class:`LinearProfileStats`
     - ``int``
     - No description available
   * - :meth:`LinearProfileStats.getPolynomialMaxima`
     - :class:`LinearProfileStats`
     - ``Set[Any]``
     - No description available
   * - :meth:`BookmarkManager.getPositions`
     - :class:`BookmarkManager`
     - ``List[Any]``
     - Returns bookmark/marker positions in spatially calibrated (**"world"**) coordinates, i.e., this manager's canonical...
   * - :meth:`DefaultSearchNode.getPredecessor`
     - :class:`DefaultSearchNode`
     - ``DefaultSearchNode``
     - No description available
   * - :meth:`BiSearchNode.getPredecessorFromGoal`
     - :class:`BiSearchNode`
     - ``BiSearchNode``
     - No description available
   * - :meth:`BiSearchNode.getPredecessorFromStart`
     - :class:`BiSearchNode`
     - ``BiSearchNode``
     - No description available
   * - :meth:`SNTPrefs.getPref`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`PolarProfileStats.getPreferredDirection`
     - :class:`PolarProfileStats`
     - ``float``
     - No description available
   * - :meth:`PolarProfileStats.getPreferredOrientation`
     - :class:`PolarProfileStats`
     - ``float``
     - No description available
   * - :meth:`SNT.getPrefs`
     - :class:`SNT`
     - ``SNTPrefs``
     - No description available
   * - :meth:`SNTUI.getPrefs`
     - :class:`SNTUI`
     - ``SNTPrefs``
     - No description available
   * - :meth:`LinearProfileStats.getPrimaryBranches`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`MultiTreeStatistics.getPrimaryBranches`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getPrimaryBranches`
     - :class:`PathStatistics`
     - ``List[Any]``
     - Gets the primary branches from the analyzed paths. Returns only those paths that are marked as primary branches,...
   * - :meth:`TreeStatistics.getPrimaryBranches`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Retrieves the primary branches of the analyzed Tree. Primary branches (or root-associated) have origin in the Tree's...
   * - :meth:`MultiTreeStatistics.getPrimaryLength`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getPrimaryLength`
     - :class:`PathStatistics`
     - ``float``
     - Gets the total length of primary branches. Calculates the sum of lengths of all paths marked as primary branches.
   * - :meth:`TreeStatistics.getPrimaryLength`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the cable length of primary branches.
   * - :meth:`MultiTreeStatistics.getPrimaryPaths`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`PathStatistics.getPrimaryPaths`
     - :class:`PathStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeStatistics.getPrimaryPaths`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Retrieves all the Paths in the analyzed Tree tagged as primary.
   * - :meth:`Bdv.getPrimarySourcePath`
     - :class:`Bdv`
     - ``str``
     - No description available
   * - :meth:`Bvv.getPrimarySourcePath`
     - :class:`Bvv`
     - ``str``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`OBJMesh.getPrincipalAxes`
     - :class:`OBJMesh`
     - ``List[Any]``
     - Computes the principal axes of the mesh using Principal Component Analysis (PCA). The principal axes represent the...
   * - :meth:`PCAnalyzer.getPrincipalAxes`
     - :class:`PCAnalyzer`
     - ``List[Any]``
     - Computes the principal axes for a collection of SNTPoints.
   * - :meth:`ImageParser2D.getProfile`
     - :class:`ImageParser2D`
     - ``Profile``
     - No description available
   * - :meth:`ImageParser3D.getProfile`
     - :class:`ImageParser3D`
     - ``Profile``
     - No description available
   * - :meth:`PolarProfileStats.getProfile`
     - :class:`PolarProfileStats`
     - ``Profile``
     - No description available
   * - :meth:`ShollStats.getProfile`
     - :class:`ShollStats`
     - ``Profile``
     - No description available
   * - :meth:`TreeParser.getProfile`
     - :class:`TreeParser`
     - ``Profile``
     - No description available
   * - :meth:`PathManagerUI.getProofReadingToolBar`
     - :class:`PathManagerUI`
     - ``Any``
     - No description available
   * - :meth:`Profile.getProperties`
     - :class:`Profile`
     - ``Any``
     - No description available
   * - :meth:`Tree.getProperties`
     - :class:`Tree`
     - ``Any``
     - Returns the Properties instance holding the persistent set of properties. Useful to associate metadata to this tree....
   * - :meth:`BinaryTracer.getPruneMode`
     - :class:`BinaryTracer`
     - ``int``
     - No description available
   * - :meth:`NormalizedProfileStats.getR`
     - :class:`NormalizedProfileStats`
     - ``float``
     - No description available
   * - :meth:`BookmarkManager.getROIs`
     - :class:`BookmarkManager`
     - ``List[Any]``
     - Returns a list of ROIs representing the bookmarks.
   * - :meth:`Profile.getROIs`
     - :class:`Profile`
     - ``Any``
     - No description available
   * - :meth:`LinearProfileStats.getRSquaredOfFit`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`NormalizedProfileStats.getRSquaredOfFit`
     - :class:`NormalizedProfileStats`
     - ``float``
     - No description available
   * - :meth:`TreeToRaster.getRadiusScale`
     - :class:`TreeToRaster`
     - ``float``
     - Gets the uniform radius multiplier applied to node radii.
   * - :meth:`LinearProfileStats.getRamificationIndex`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`GrowthAnalyzer.getRapidThresholdMultiple`
     - :class:`GrowthAnalyzer`
     - ``float``
     - No description available
   * - :meth:`TreeToRaster.getRasterOrigin`
     - :class:`TreeToRaster`
     - ``List[float]``
     - Gets the position, in the tree's coordinate system, of the center of voxel (0, 0, 0) of the image returned by...
   * - :meth:`TreeToRaster.getRasterVoxelCount`
     - :class:`TreeToRaster`
     - ``int``
     - Gets the number of voxels of the image `rasterize()` would allocate with the current settings, so that callers can...
   * - :meth:`MultiTreeStatistics.getRawValues`
     - :class:`MultiTreeStatistics`
     - ``SNTTable``
     - No description available
   * - :meth:`SNTUtils.getReadableVersion`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`FlyCircuitLoader.getReader`
     - :class:`FlyCircuitLoader`
     - ``Any``
     - Gets the SWC data associated with the specified cell ID as a reader
   * - :meth:`NeuroMorphoLoader.getReader`
     - :class:`NeuroMorphoLoader`
     - ``Any``
     - Gets the SWC data associated with the specified cell ID as a reader
   * - :meth:`RemoteSWCLoader.getReader`
     - :class:`RemoteSWCLoader`
     - ``Any``
     - No description available
   * - :meth:`SNTService.getRecViewer`
     - :class:`SNTService`
     - ``Viewer3D``
     - Returns a reference to an opened Reconstruction Viewer (standalone instance). *
   * - :meth:`SNTPrefs.getRecentDir`
     - :class:`SNTPrefs`
     - ``str``
     - No description available
   * - :meth:`AutoTraceConfig.getRecommendations`
     - :class:`AutoTraceConfig`
     - ``List[Any]``
     - No description available
   * - :meth:`AutoTraceConfig.getReconnectMaxAngleDeg`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getReconnectMaxBridgeDist`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getReconnectMinContraction`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`IOUtils.getReconstructionExtensions`
     - :class:`IOUtils`
     - ``List[str]``
     - Returns the extensions (lower case, without the leading period) of the supported reconstruction formats, optionally...
   * - :meth:`SNTUtils.getReconstructionFiles`
     - :class:`SNTUtils`
     - ``List[str]``
     - Retrieves a list of reconstruction files stored in a common directory matching the specified criteria.
   * - :meth:`FlyCircuitLoader.getReconstructionURL`
     - :class:`FlyCircuitLoader`
     - ``str``
     - Gets the URL of the SWC file associated with the specified cell ID.
   * - :meth:`NeuroMorphoLoader.getReconstructionURL`
     - :class:`NeuroMorphoLoader`
     - ``str``
     - Gets the URL of the SWC file associated with the specified cell ID. If the CCF version is requested but not available,...
   * - :meth:`RemoteSWCLoader.getReconstructionURL`
     - :class:`RemoteSWCLoader`
     - ``str``
     - No description available
   * - :meth:`SNTUI.getReconstructionViewer`
     - :class:`SNTUI`
     - ``Viewer3D``
     - Gets the Reconstruction Viewer.
   * - :meth:`SNTUI.getRecorder`
     - :class:`SNTUI`
     - ``Any``
     - No description available
   * - :meth:`Viewer3D.getRecorder`
     - :class:`Viewer3D`
     - ``Any``
     - Gets the script recorder for this viewer, optionally creating one if needed.
   * - :meth:`VFBUtils.getRefBrain`
     - :class:`VFBUtils`
     - ``OBJMesh``
     - Retrieves the surface mesh of an adult Drosophila template brain. No Internet connection is required, as these meshes...
   * - :meth:`ZBAtlasUtils.getRefBrain`
     - :class:`ZBAtlasUtils`
     - ``OBJMesh``
     - Retrieves the surface mesh (outline) of the zebrafish template brain.
   * - :meth:`SpectralSimilarity.getReferenceColor`
     - :class:`SpectralSimilarity`
     - ``List[float]``
     - Returns the reference color vector used by this filter.
   * - :meth:`NormalizedProfileStats.getRegression`
     - :class:`NormalizedProfileStats`
     - ``Any``
     - No description available
   * - :meth:`StrahlerAnalyzer.getRelativeExtensionAngle`
     - :class:`StrahlerAnalyzer`
     - ``float``
     - Computes the relative extension angle for a StrahlerAnalyzer branch by finding the parent direction from the graph...
   * - :meth:`MultiTreeStatistics.getRemoteBifAngles`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`PathStatistics.getRemoteBifAngles`
     - :class:`PathStatistics`
     - ``List[Any]``
     - No description available
   * - :meth:`TreeStatistics.getRemoteBifAngles`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Gets the angle between each bifurcation point and its children in the simplified graph, which comprise either branch...
   * - :meth:`BvvUtils.getRenderQuality`
     - :class:`BvvUtils`
     - ``Any``
     - No description available
   * - :meth:`Bdv.getRenderSettleTime`
     - :class:`Bdv`
     - ``int``
     - No description available
   * - :meth:`Bvv.getRenderSettleTime`
     - :class:`Bvv`
     - ``int``
     - No description available
   * - :meth:`Bdv.getRenderedTrees`
     - :class:`Bdv`
     - ``List[Any]``
     - No description available
   * - :meth:`Bvv.getRenderedTrees`
     - :class:`Bvv`
     - ``List[Any]``
     - No description available
   * - :meth:`Bdv.getRenderingOptions`
     - :class:`Bdv`
     - ``Any``
     - Returns the rendering options controlling path thickness, transparency, etc. For BDV, slab clipping options have no...
   * - :meth:`Bvv.getRenderingOptions`
     - :class:`Bvv`
     - ``Any``
     - Gets the path rendering options for controlling thickness, transparency, etc.
   * - :meth:`PolarProfileStats.getReport`
     - :class:`PolarProfileStats`
     - ``Any``
     - No description available
   * - :meth:`SNTPrefs.getRequireShiftToFork`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`AutoTraceConfig.getResampleStep`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`Path.getResampledPath`
     - :class:`Path`
     - ``Path``
     - Returns a new Path in which nodes have been resampled to ensure uniform spacing along the path.
   * - :meth:`PathProfiler.getResampledValues`
     - :class:`PathProfiler`
     - ``List[float]``
     - Resamples the intensity profile of a path onto a uniform distance grid via linear interpolation. Entries beyond the...
   * - :meth:`BiSearch.getResult`
     - :class:`BiSearch`
     - ``Path``
     - No description available
   * - :meth:`FillerThread.getResult`
     - :class:`FillerThread`
     - ``Path``
     - No description available
   * - :meth:`SearchThread.getResult`
     - :class:`SearchThread`
     - ``Path``
     - No description available
   * - :meth:`TracerThread.getResult`
     - :class:`TracerThread`
     - ``Path``
     - No description available
   * - :meth:`GrowthAnalyzer.getRetractionThreshold`
     - :class:`GrowthAnalyzer`
     - ``float``
     - No description available
   * - :meth:`BookmarkManager.getRois`
     - :class:`BookmarkManager`
     - ``List[Any]``
     - Creates a list of `PointRoi`s from XYZCT locations with a color tag.
   * - :meth:`DirectedWeightedGraph.getRoot`
     - :class:`DirectedWeightedGraph`
     - ``SWCPoint``
     - No description available
   * - :meth:`DirectedWeightedSubgraph.getRoot`
     - :class:`DirectedWeightedSubgraph`
     - ``SWCPoint``
     - No description available
   * - :meth:`Tree.getRoot`
     - :class:`Tree`
     - ``Any``
     - Gets the first node of the main primary path of this tree
   * - :meth:`MultiTreeStatistics.getRootAngleAnalyzer`
     - :class:`MultiTreeStatistics`
     - ``RootAngleAnalyzer``
     - No description available
   * - :meth:`PathStatistics.getRootAngleAnalyzer`
     - :class:`PathStatistics`
     - ``RootAngleAnalyzer``
     - No description available
   * - :meth:`TreeStatistics.getRootAngleAnalyzer`
     - :class:`TreeStatistics`
     - ``RootAngleAnalyzer``
     - Gets the `RootAngleAnalyzer` instance associated with this TreeStatistics instance.
   * - :meth:`MultiTreeStatistics.getRootAngleMetric`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getRootAngleMetric`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getRootAngleMetric`
     - :class:`TreeStatistics`
     - ``float``
     - Convenience method to obtain a single-value metric from `RootAngleAnalyzer`.
   * - :meth:`StrahlerAnalyzer.getRootAssociatedBranches`
     - :class:`StrahlerAnalyzer`
     - ``List[Any]``
     - No description available
   * - :meth:`AllenUtils.getRootMesh`
     - :class:`AllenUtils`
     - ``OBJMesh``
     - Retrieves the surface contours for the Allen Mouse Brain Atlas (CCF), bundled with SNT.
   * - :meth:`StrahlerAnalyzer.getRootNumber`
     - :class:`StrahlerAnalyzer`
     - ``int``
     - No description available
   * - :meth:`TreeUtils.getRootPath`
     - :class:`TreeUtils`
     - ``Path``
     - Gets the root path of the tree containing the given path.
   * - :meth:`BinaryTracer.getRootRoiStrategy`
     - :class:`BinaryTracer`
     - ``int``
     - No description available
   * - :meth:`DiskBackedGWDTTracer.getRootStrategy`
     - :class:`DiskBackedGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`GWDTTracer.getRootStrategy`
     - :class:`GWDTTracer`
     - ``int``
     - No description available
   * - :meth:`SparseGWDTTracer.getRootStrategy`
     - :class:`SparseGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getRoundness`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - Gets the roundness of the convex hull, which measures how round or circular the convex hull is. Values closer to 1...
   * - :meth:`Bdv.getSNT`
     - :class:`Bdv`
     - ``SNT``
     - No description available
   * - :meth:`Bvv.getSNT`
     - :class:`Bvv`
     - ``SNT``
     - No description available
   * - :meth:`PathManagerUI.getSNT`
     - :class:`PathManagerUI`
     - ``SNT``
     - Gets the SNT instance associated with this Path Manager.
   * - :meth:`MouseLightLoader.getSWC`
     - :class:`MouseLightLoader`
     - ``str``
     - Gets all the data associated with this reconstruction in the SWC format.
   * - :meth:`PathAndFillManager.getSWCFor`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - Converts a collection of connected Path objects into SWC points for export. SWC is the standardized format used for...
   * - :meth:`Path.getSWCType`
     - :class:`Path`
     - ``int``
     - Gets the SWC type.
   * - :meth:`Tree.getSWCTypeMap`
     - :class:`Tree`
     - ``Dict[str, Any]``
     - Returns the SWC Type flags used by SNT.
   * - :meth:`Tree.getSWCTypeNames`
     - :class:`Tree`
     - ``Set[Any]``
     - Gets the set of SWC type labels present in this tree with optional soma inclusion in a readable form.
   * - :meth:`Tree.getSWCTypes`
     - :class:`Tree`
     - ``Set[Any]``
     - Gets the set of SWC types present in this tree with optional soma inclusion.
   * - :meth:`Path.getSWCcolor`
     - :class:`Path`
     - ``Any``
     - Gets the default SWC colors used by SNT.
   * - :meth:`Path.getSWCtypeName`
     - :class:`Path`
     - ``str``
     - Gets the SWC type label associated with the specified type flag. SNT follows the specification detailed at...
   * - :meth:`Path.getSWCtypeNames`
     - :class:`Path`
     - ``List[Any]``
     - Gets the list of string representations of SWC types
   * - :meth:`Path.getSWCtypes`
     - :class:`Path`
     - ``List[Any]``
     - Gets the list of SWC types.
   * - :meth:`MouseLightLoader.getSampleInfo`
     - :class:`MouseLightLoader`
     - ``str``
     - Gets sample information for this neuron.
   * - :meth:`SNTUtils.getSanitizedUnit`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`Bdv.getSceneCenter`
     - :class:`Bdv`
     - ``SNTPoint``
     - No description available
   * - :meth:`Bvv.getSceneCenter`
     - :class:`Bvv`
     - ``SNTPoint``
     - The world-space point currently at the center of this viewer's display: the intensity-peak result of...
   * - :meth:`SNTService.getSciViewSNT`
     - :class:`SNTService`
     - ``Any``
     - No description available
   * - :meth:`SNTUI.getSciViewSNT`
     - :class:`SNTUI`
     - ``Any``
     - Gets the SciViewSNT instance.
   * - :meth:`DiskBackedGWDTTracer.getScoreMap`
     - :class:`DiskBackedGWDTTracer`
     - ``Any``
     - No description available
   * - :meth:`GWDTTracer.getScoreMap`
     - :class:`GWDTTracer`
     - ``Any``
     - No description available
   * - :meth:`SparseGWDTTracer.getScoreMap`
     - :class:`SparseGWDTTracer`
     - ``Any``
     - No description available
   * - :meth:`AutoTraceConfig.getScoreMapScales`
     - :class:`AutoTraceConfig`
     - ``List[float]``
     - No description available
   * - :meth:`BiSearchArtist.getSearch`
     - :class:`BiSearchArtist`
     - ``Any``
     - No description available
   * - :meth:`FillerThreadArtist.getSearch`
     - :class:`FillerThreadArtist`
     - ``Any``
     - No description available
   * - :meth:`SearchThreadArtist.getSearch`
     - :class:`SearchThreadArtist`
     - ``Any``
     - No description available
   * - :meth:`SNT.getSearchImageType`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getSearchType`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`PathManagerUI.getSearchable`
     - :class:`PathManagerUI`
     - ``Any``
     - Gets the Searchable interface for the JTree.
   * - :meth:`SNT.getSecondaryData`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`SNT.getSecondaryDataAsImp`
     - :class:`SNT`
     - ``Any``
     - Retrieves the 'secondary image' data currently loaded in memory as an ImagePlus object. Returned image is always of...
   * - :meth:`SNT.getSecondaryImageMinMax`
     - :class:`SNT`
     - ``List[float]``
     - No description available
   * - :meth:`ShollAnalyzer.getSecondaryMaxima`
     - :class:`ShollAnalyzer`
     - ``List[Any]``
     - No description available
   * - :meth:`Path.getSection`
     - :class:`Path`
     - ``Path``
     - Gets a section between two nodes of this Path.
   * - :meth:`SNT.getSeedOverlay`
     - :class:`SNT`
     - ``SeedOverlay``
     - Returns the `SeedOverlay` associated with this SNT instance. The overlay holds candidate `SeedPoint`s (e.g., output of...
   * - :meth:`PathAndFillManager.getSelectedPaths`
     - :class:`PathAndFillManager`
     - ``Set[Any]``
     - Gets all paths selected in the GUI
   * - :meth:`PathManagerUI.getSelectedPaths`
     - :class:`PathManagerUI`
     - ``List[Any]``
     - Gets the paths currently selected in the Manager's `JTree` list.
   * - :meth:`SNT.getSelectedPaths`
     - :class:`SNT`
     - ``List[Any]``
     - No description available
   * - :meth:`SNTService.getSelectedPaths`
     - :class:`SNTService`
     - ``List[Any]``
     - Gets the paths currently selected in the Path Manager list.
   * - :meth:`PathManagerUI.getSelectedPathsOrganizedByTrees`
     - :class:`PathManagerUI`
     - ``Dict[str, Any]``
     - Gets the paths currently selected in the Manager's `JTree` list as `Tree`s.
   * - :meth:`SeedOverlay.getSelectedSeeds`
     - :class:`SeedOverlay`
     - ``Set[Any]``
     - No description available
   * - :meth:`SNTPrefs.getSessionsDir`
     - :class:`SNTPrefs`
     - ``str``
     - Returns the sessions directory, or null if workspace doesn't exist. Does NOT create directories.
   * - :meth:`MultiTreeStatistics.getShollAnalyzer`
     - :class:`MultiTreeStatistics`
     - ``ShollAnalyzer``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getShollAnalyzer`
     - :class:`PathStatistics`
     - ``ShollAnalyzer``
     - No description available
   * - :meth:`TreeStatistics.getShollAnalyzer`
     - :class:`TreeStatistics`
     - ``ShollAnalyzer``
     - Gets the `ShollAnalyzer` instance associated with this TreeStatistics instance. Note that changes to `ShollAnalyzer`...
   * - :meth:`NormalizedProfileStats.getShollDecay`
     - :class:`NormalizedProfileStats`
     - ``float``
     - No description available
   * - :meth:`DirectedWeightedGraph.getShortestPath`
     - :class:`DirectedWeightedGraph`
     - ``Path``
     - No description available
   * - :meth:`DirectedWeightedGraph.getShortestPathVertices`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`DirectedWeightedGraph.getSimplifiedGraph`
     - :class:`DirectedWeightedGraph`
     - ``DirectedWeightedGraph``
     - No description available
   * - :meth:`BinaryTracer.getSingleGraph`
     - :class:`BinaryTracer`
     - ``DirectedWeightedGraph``
     - No description available
   * - :meth:`SNT.getSinglePane`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`SNT.getSingleSelectedPath`
     - :class:`SNT`
     - ``Path``
     - No description available
   * - :meth:`BinaryTracer.getSingleTree`
     - :class:`BinaryTracer`
     - ``Tree``
     - No description available
   * - :meth:`MultiTreeColorMapper.getSingleValueMetrics`
     - :class:`MultiTreeColorMapper`
     - ``List[Any]``
     - Gets the list of single-value mapping metrics.
   * - :meth:`ShollAnalyzer.getSingleValueMetrics`
     - :class:`ShollAnalyzer`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getSize`
     - :class:`ConvexHullAnalyzer`
     - ``float``
     - Gets the size (area or volume) of the convex hull, which is the area for 2D hulls or the volume for 3D hulls.
   * - :meth:`Tree.getSkeleton`
     - :class:`Tree`
     - ``Any``
     - Retrieves the rasterized skeleton of this tree at 1:1 scaling.
   * - :meth:`Tree.getSkeleton2D`
     - :class:`Tree`
     - ``Any``
     - Retrieves a 2D projection of the rasterized skeleton of this tree at 1:1 scaling.
   * - :meth:`LinearProfileStats.getSkewness`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`Bvv.getSlab`
     - :class:`Bvv`
     - ``List[float]``
     - Gets the slab set by `setSlab(double)`.
   * - :meth:`Bvv.getSlabAxis`
     - :class:`Bvv`
     - ``int``
     - Gets the world axis currently aligned with the viewing (depth) direction, i.e., the axis along which `getSlab()` bounds...
   * - :meth:`SearchImageStack.getSlice`
     - :class:`SearchImageStack`
     - ``Any``
     - No description available
   * - :meth:`ImpUtils.getSliceLabels`
     - :class:`ImpUtils`
     - ``List[Any]``
     - No description available
   * - :meth:`NormalizedProfileStats.getSlope`
     - :class:`NormalizedProfileStats`
     - ``float``
     - No description available
   * - :meth:`Path.getSmoothedPath`
     - :class:`Path`
     - ``Path``
     - Returns a smoothed version of this path using a simple moving average filter.
   * - :meth:`MouseLightLoader.getSomaCompartment`
     - :class:`MouseLightLoader`
     - ``AllenCompartment``
     - Gets the brain compartment containing the soma.
   * - :meth:`MouseLightLoader.getSomaLocation`
     - :class:`MouseLightLoader`
     - ``SWCPoint``
     - Gets the soma location for this neuron.
   * - :meth:`Tree.getSomaNodes`
     - :class:`Tree`
     - ``List[Any]``
     - Gets the list of all nodes tagged as `Path.SWC_SOMA`.
   * - :meth:`DiskBackedGWDTTracer.getSomaRoi`
     - :class:`DiskBackedGWDTTracer`
     - ``Any``
     - No description available
   * - :meth:`GWDTTracer.getSomaRoi`
     - :class:`GWDTTracer`
     - ``Any``
     - No description available
   * - :meth:`SparseGWDTTracer.getSomaRoi`
     - :class:`SparseGWDTTracer`
     - ``Any``
     - No description available
   * - :meth:`OBJMesh.getSourceAnnotation`
     - :class:`OBJMesh`
     - ``Any``
     - Returns the `BrainAnnotation` (atlas compartment) from which this mesh was retrieved, or null if this mesh was loaded...
   * - :meth:`Bdv.getSourceCount`
     - :class:`Bdv`
     - ``int``
     - No description available
   * - :meth:`Bvv.getSourceCount`
     - :class:`Bvv`
     - ``int``
     - No description available
   * - :meth:`Bdv.getSourceData`
     - :class:`Bdv`
     - ``Any``
     - No description available
   * - :meth:`Bvv.getSourceData`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`Bdv.getSourceLevels`
     - :class:`Bdv`
     - ``List[Any]``
     - No description available
   * - :meth:`Bvv.getSourceLevels`
     - :class:`Bvv`
     - ``List[Any]``
     - No description available
   * - :meth:`Bdv.getSourceName`
     - :class:`Bdv`
     - ``str``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getSourceName`
     - :class:`Bvv`
     - ``str``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bdv.getSourcePaths`
     - :class:`Bdv`
     - ``List[Any]``
     - No description available
   * - :meth:`Bvv.getSourcePaths`
     - :class:`Bvv`
     - ``List[Any]``
     - No description available
   * - :meth:`Fill.getSourcePaths`
     - :class:`Fill`
     - ``Set[Any]``
     - Returns the set of source paths for the filled structure.
   * - :meth:`FillerThread.getSourcePaths`
     - :class:`FillerThread`
     - ``Set[Any]``
     - Returns the paths this fill originated from.
   * - :meth:`Fill.getSourcePathsStringHuman`
     - :class:`Fill`
     - ``str``
     - No description available
   * - :meth:`Fill.getSourcePathsStringMachine`
     - :class:`Fill`
     - ``str``
     - No description available
   * - :meth:`BvvMultiSource.getSources`
     - :class:`BvvMultiSource`
     - ``List[Any]``
     - No description available
   * - :meth:`Bdv.getSourcesAsImg`
     - :class:`Bdv`
     - ``Any``
     - No description available
   * - :meth:`Bvv.getSourcesAsImg`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`ImgUtils.getSpacing`
     - :class:`ImgUtils`
     - ``List[float]``
     - Returns the voxel spacing for a specific axis type, defaulting to 1.0 if the axis is absent or has zero scale. Unlike...
   * - :meth:`ImgUtils.getSpacingUnits`
     - :class:`ImgUtils`
     - ``str``
     - Extracts spacing units from an ImgPlus.
   * - :meth:`NeurolucidaImporter.getSpacingUnits`
     - :class:`NeurolucidaImporter`
     - ``str``
     - Returns the spacing units string (default "um").
   * - :meth:`SNT.getSpacingUnits`
     - :class:`SNT`
     - ``str``
     - No description available
   * - :meth:`Tree.getSparseGraph`
     - :class:`Tree`
     - ``Any``
     - Assembles a memory-efficient CSR-backed `DirectedWeightedGraph` from this Tree. Functionally equivalent to `getGraph()`...
   * - :meth:`InsectBrainUtils.getSpeciesNeuronIDs`
     - :class:`InsectBrainUtils`
     - ``List[Any]``
     - No description available
   * - :meth:`AutoTraceConfig.getSphereOverlapThreshold`
     - :class:`AutoTraceConfig`
     - ``float``
     - No description available
   * - :meth:`Path.getSpineOrVaricosityCount`
     - :class:`Path`
     - ``int``
     - Gets the number of spines or varicosities associated with this path.
   * - :meth:`MultiTreeStatistics.getSpineOrVaricosityDensity`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getSpineOrVaricosityDensity`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getSpineOrVaricosityDensity`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the overall density of spines/varicosities associated with this tree
   * - :meth:`TreeProperties.getStandardizedCompartment`
     - :class:`TreeProperties`
     - ``str``
     - No description available
   * - :meth:`ArrayStorageBackend.getState`
     - :class:`ArrayStorageBackend`
     - ``int``
     - No description available
   * - :meth:`BiSearchNode.getState`
     - :class:`BiSearchNode`
     - ``Any``
     - No description available
   * - :meth:`DiskBackedStorageBackend.getState`
     - :class:`DiskBackedStorageBackend`
     - ``int``
     - No description available
   * - :meth:`SNTUI.getState`
     - :class:`SNTUI`
     - ``int``
     - Gets the current UI state.
   * - :meth:`SparseStorageBackend.getState`
     - :class:`SparseStorageBackend`
     - ``int``
     - No description available
   * - :meth:`BiSearchNode.getStateFromGoal`
     - :class:`BiSearchNode`
     - ``Any``
     - No description available
   * - :meth:`BiSearchNode.getStateFromStart`
     - :class:`BiSearchNode`
     - ``Any``
     - No description available
   * - :meth:`SNTService.getStatistics`
     - :class:`SNTService`
     - ``TreeStatistics``
     - Returns a `TreeStatistics` instance constructed from current Paths.
   * - :meth:`SNT.getStats`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`ShollPlot.getStats`
     - :class:`ShollPlot`
     - ``ShollStats``
     - No description available
   * - :meth:`SNT.getStatsSecondary`
     - :class:`SNT`
     - ``Any``
     - No description available
   * - :meth:`CurationManager.getStatusSummary`
     - :class:`CurationManager`
     - ``str``
     - Generates a summary string for the status bar: shows the most severe warning, suitable for display in the QUERY_KEEP...
   * - :meth:`MultiTreeStatistics.getStrahlerAnalyzer`
     - :class:`MultiTreeStatistics`
     - ``StrahlerAnalyzer``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getStrahlerAnalyzer`
     - :class:`PathStatistics`
     - ``StrahlerAnalyzer``
     - No description available
   * - :meth:`TreeStatistics.getStrahlerAnalyzer`
     - :class:`TreeStatistics`
     - ``StrahlerAnalyzer``
     - Gets the `StrahlerAnalyzer` instance associated with this TreeStatistics instance
   * - :meth:`MultiTreeStatistics.getStrahlerBifurcationRatio`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getStrahlerBifurcationRatio`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`TreeStatistics.getStrahlerBifurcationRatio`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the average `Strahler bifurcation ratio` of analyzed tree.
   * - :meth:`MultiTreeStatistics.getStrahlerNumber`
     - :class:`MultiTreeStatistics`
     - ``int``
     - No description available
   * - :meth:`PathStatistics.getStrahlerNumber`
     - :class:`PathStatistics`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getStrahlerNumber`
     - :class:`TreeStatistics`
     - ``int``
     - Gets the highest `Strahler number` of the analyzed tree.
   * - :meth:`DirectedWeightedGraph.getSubgraph`
     - :class:`DirectedWeightedGraph`
     - ``DirectedWeightedSubgraph``
     - No description available
   * - :meth:`PathFitter.getSucceeded`
     - :class:`PathFitter`
     - ``bool``
     - Checks whether the fit succeeded.
   * - :meth:`LinearProfileStats.getSum`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`LinearProfileStats.getSumSq`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`AutoTraceConfig.getSummary`
     - :class:`AutoTraceConfig`
     - ``str``
     - No description available
   * - :meth:`SNTTable.getSummaryRow`
     - :class:`SNTTable`
     - ``int``
     - No description available
   * - :meth:`ShollTable.getSummaryRow`
     - :class:`ShollTable`
     - ``int``
     - No description available
   * - :meth:`GrowthAnalysisResults.getSummaryStatistics`
     - :class:`GrowthAnalysisResults`
     - ``Any``
     - No description available
   * - :meth:`MultiTreeStatistics.getSummaryStats`
     - :class:`MultiTreeStatistics`
     - ``Any``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getSummaryStats`
     - :class:`PathStatistics`
     - ``Any``
     - Description copied from class: `TreeStatistics`
   * - :meth:`TreeStatistics.getSummaryStats`
     - :class:`TreeStatistics`
     - ``Any``
     - Computes the `SummaryStatistics` for the specified measurement.
   * - :meth:`OBJMesh.getSymmetryAxis`
     - :class:`OBJMesh`
     - ``int``
     - No description available
   * - :meth:`ImpUtils.getSystemClipboard`
     - :class:`ImpUtils`
     - ``Any``
     - Retrieves an ImagePlus from the system clipboard
   * - :meth:`MultiTreeStatistics.getTable`
     - :class:`MultiTreeStatistics`
     - ``Any``
     - No description available
   * - :meth:`NodeProfiler.getTable`
     - :class:`NodeProfiler`
     - ``SNTTable``
     - No description available
   * - :meth:`PathStatistics.getTable`
     - :class:`PathStatistics`
     - ``Any``
     - No description available
   * - :meth:`SNTService.getTable`
     - :class:`SNTService`
     - ``SNTTable``
     - Returns a reference to SNT's main table of measurements.
   * - :meth:`SNTUI.getTable`
     - :class:`SNTUI`
     - ``SNTTable``
     - No description available
   * - :meth:`TreeStatistics.getTable`
     - :class:`TreeStatistics`
     - ``Any``
     - Gets the table currently being used by this TreeStatistics instance
   * - :meth:`RootAngleAnalyzer.getTaggedGraph`
     - :class:`RootAngleAnalyzer`
     - ``DirectedWeightedGraph``
     - No description available
   * - :meth:`RootAngleAnalyzer.getTaggedTree`
     - :class:`RootAngleAnalyzer`
     - ``Tree``
     - Returns a recolored copy of the analyzed tree with the root angles assigned to its node values.
   * - :meth:`SWCPoint.getTags`
     - :class:`SWCPoint`
     - ``str``
     - Gets the tags associated with this point.
   * - :meth:`Path.getTangent`
     - :class:`Path`
     - ``None``
     - No description available
   * - :meth:`SNTPrefs.getTemp`
     - :class:`SNTPrefs`
     - ``str``
     - Gets a temporary string preference value that will be cleared at session end.
   * - :meth:`MultiTreeStatistics.getTerminalBranches`
     - :class:`MultiTreeStatistics`
     - ``List[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getTerminalBranches`
     - :class:`PathStatistics`
     - ``List[Any]``
     - Gets the terminal branches from the analyzed paths. Returns paths that have children, representing non-terminal...
   * - :meth:`TreeStatistics.getTerminalBranches`
     - :class:`TreeStatistics`
     - ``List[Any]``
     - Retrieves the terminal branches of the analyzed Tree. A terminal branch corresponds to the section of a terminal Path...
   * - :meth:`MultiTreeStatistics.getTerminalLength`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getTerminalLength`
     - :class:`PathStatistics`
     - ``float``
     - Gets the total length of terminal branches. Calculates the sum of lengths of all terminal branches as defined by...
   * - :meth:`TreeStatistics.getTerminalLength`
     - :class:`TreeStatistics`
     - ``float``
     - Gets the cable length of terminal branches
   * - :meth:`SNTPrefs.getThreads`
     - :class:`SNTPrefs`
     - ``int``
     - Gets the current number of threads setting.
   * - :meth:`AnnotationGraph.getThreshold`
     - :class:`AnnotationGraph`
     - ``float``
     - No description available
   * - :meth:`Fill.getThreshold`
     - :class:`Fill`
     - ``float``
     - No description available
   * - :meth:`FillerThread.getThreshold`
     - :class:`FillerThread`
     - ``float``
     - No description available
   * - :meth:`PathProfiler.getTimeProfile`
     - :class:`PathProfiler`
     - ``List[Any]``
     - Gets the time profile for the specified path as a list of `getValues(Path, int, int)` profiles, with one entry per...
   * - :meth:`SNTUtils.getTimeStamp`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`GrowthAnalysisResults.getTimeUnits`
     - :class:`GrowthAnalysisResults`
     - ``str``
     - No description available
   * - :meth:`SNTPrefs.getTipDetectionDir`
     - :class:`SNTPrefs`
     - ``str``
     - Returns the directory of the saved tip detection parameters, or null if workspace doesn't exist.
   * - :meth:`DiskBackedGWDTTracer.getTipExtensionDistance`
     - :class:`DiskBackedGWDTTracer`
     - ``float``
     - No description available
   * - :meth:`GWDTTracer.getTipExtensionDistance`
     - :class:`GWDTTracer`
     - ``float``
     - No description available
   * - :meth:`SparseGWDTTracer.getTipExtensionDistance`
     - :class:`SparseGWDTTracer`
     - ``float``
     - No description available
   * - :meth:`DirectedWeightedGraph.getTips`
     - :class:`DirectedWeightedGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`DirectedWeightedSubgraph.getTips`
     - :class:`DirectedWeightedSubgraph`
     - ``List[Any]``
     - No description available
   * - :meth:`MultiTreeStatistics.getTips`
     - :class:`MultiTreeStatistics`
     - ``Set[Any]``
     - Description copied from class: `TreeStatistics`
   * - :meth:`PathStatistics.getTips`
     - :class:`PathStatistics`
     - ``Set[Any]``
     - No description available
   * - :meth:`Tree.getTips`
     - :class:`Tree`
     - ``List[Any]``
     - Gets the end points (tips) of the graph. This is simply an alias for `DirectedWeightedGraph.getTips()`.
   * - :meth:`TreeStatistics.getTips`
     - :class:`TreeStatistics`
     - ``Set[Any]``
     - Gets the position of all tips in the analyzed tree that are within the specified distance range from the root. This...
   * - :meth:`SNTChart.getTitle`
     - :class:`SNTChart`
     - ``str``
     - No description available
   * - :meth:`SNTTable.getTitle`
     - :class:`SNTTable`
     - ``str``
     - Gets the title of the table. Returns the table's title, or "SNT Measurements" if no title has been set.
   * - :meth:`ShollTable.getTitle`
     - :class:`ShollTable`
     - ``str``
     - No description available
   * - :meth:`Viewer2D.getTitle`
     - :class:`Viewer2D`
     - ``str``
     - Gets the plot display title.
   * - :meth:`DirectedWeightedGraph.getTopologicalOrderIterator`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`GrowthAnalysisResults.getTotalPhaseCount`
     - :class:`GrowthAnalysisResults`
     - ``int``
     - No description available
   * - :meth:`DiskBackedGWDTTracer.getTracedRegionBuffer`
     - :class:`DiskBackedGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`GWDTTracer.getTracedRegionBuffer`
     - :class:`GWDTTracer`
     - ``int``
     - No description available
   * - :meth:`SparseGWDTTracer.getTracedRegionBuffer`
     - :class:`SparseGWDTTracer`
     - ``int``
     - No description available
   * - :meth:`SNTUI.getTracingCanvas`
     - :class:`SNTUI`
     - ``TracerCanvas``
     - No description available
   * - :meth:`SNTUI.getTracingCanvasPopupMenu`
     - :class:`SNTUI`
     - ``Any``
     - No description available
   * - :meth:`SeedOverlay.getTransparency`
     - :class:`SeedOverlay`
     - ``float``
     - No description available
   * - :meth:`ConvexHullAnalyzer.getTree`
     - :class:`ConvexHullAnalyzer`
     - ``Tree``
     - Gets the tree being analyzed.
   * - :meth:`DirectedWeightedGraph.getTree`
     - :class:`DirectedWeightedGraph`
     - ``Tree``
     - No description available
   * - :meth:`DirectedWeightedSubgraph.getTree`
     - :class:`DirectedWeightedSubgraph`
     - ``Tree``
     - No description available
   * - :meth:`FlyCircuitLoader.getTree`
     - :class:`FlyCircuitLoader`
     - ``Tree``
     - Gets the collection of Paths for the specified cell ID
   * - :meth:`InsectBrainLoader.getTree`
     - :class:`InsectBrainLoader`
     - ``Tree``
     - Gets the collection of Paths for the specified cell ID
   * - :meth:`MouseLightLoader.getTree`
     - :class:`MouseLightLoader`
     - ``Tree``
     - Script-friendly method to extract the entire neuron as a collection of Paths.
   * - :meth:`NeuroMorphoLoader.getTree`
     - :class:`NeuroMorphoLoader`
     - ``Tree``
     - Gets the collection of Paths for the specified cell ID
   * - :meth:`PathAndFillManager.getTree`
     - :class:`PathAndFillManager`
     - ``Tree``
     - Returns the specified Tree.
   * - :meth:`RemoteSWCLoader.getTree`
     - :class:`RemoteSWCLoader`
     - ``Tree``
     - No description available
   * - :meth:`SNTService.getTree`
     - :class:`SNTService`
     - ``Tree``
     - Gets the collection of paths listed in the Path Manager as a `Tree` object.
   * - :meth:`TreeParser.getTree`
     - :class:`TreeParser`
     - ``Tree``
     - No description available
   * - :meth:`Viewer3D.getTree`
     - :class:`Viewer3D`
     - ``Tree``
     - Gets the tree associated with the specified label.
   * - :meth:`Path.getTreeID`
     - :class:`Path`
     - ``int``
     - Gets the identifier of the `Tree` associated to this Path (if any).
   * - :meth:`Tree.getTreeID`
     - :class:`Tree`
     - ``int``
     - Returns the ID shared by every `Path` in this tree (see `Path.getTreeID()`), i.e., the arbor's identity as tracked by...
   * - :meth:`Path.getTreeLabel`
     - :class:`Path`
     - ``str``
     - No description available
   * - :meth:`AllenUtils.getTreeModel`
     - :class:`AllenUtils`
     - ``Any``
     - Retrieves the Allen CCF hierarchical tree data.
   * - :meth:`AllenCompartment.getTreePath`
     - :class:`AllenCompartment`
     - ``List[Any]``
     - Gets the tree path of this compartment. The TreePath is the list of parent compartments that uniquely identify this...
   * - :meth:`DirectedWeightedGraph.getTreeWithSamePathStructure`
     - :class:`DirectedWeightedGraph`
     - ``Tree``
     - No description available
   * - :meth:`AnnotationGraph.getTrees`
     - :class:`AnnotationGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`BinaryTracer.getTrees`
     - :class:`BinaryTracer`
     - ``List[Any]``
     - No description available
   * - :meth:`DirectedWeightedGraph.getTrees`
     - :class:`DirectedWeightedGraph`
     - ``List[Any]``
     - No description available
   * - :meth:`FlyCircuitLoader.getTrees`
     - :class:`FlyCircuitLoader`
     - ``List[Any]``
     - No description available
   * - :meth:`MouseLightLoader.getTrees`
     - :class:`MouseLightLoader`
     - ``List[Any]``
     - Retrieves multiple neurons concurrently, reporting progress.
   * - :meth:`NeuroMorphoLoader.getTrees`
     - :class:`NeuroMorphoLoader`
     - ``List[Any]``
     - Retrieves multiple neurons concurrently, see `RemoteRetriever`.
   * - :meth:`NeurolucidaImporter.getTrees`
     - :class:`NeurolucidaImporter`
     - ``List[Any]``
     - Returns the parsed trees (one per `` element in the file).
   * - :meth:`PathAndFillManager.getTrees`
     - :class:`PathAndFillManager`
     - ``List[Any]``
     - Returns all the paths associated with this PathAndFillManager instance, grouped by Tree.
   * - :meth:`RemoteSWCLoader.getTrees`
     - :class:`RemoteSWCLoader`
     - ``List[Any]``
     - Retrieves multiple reconstructions concurrently, see `RemoteRetriever`.
   * - :meth:`SNTService.getTrees`
     - :class:`SNTService`
     - ``List[Any]``
     - Gets the collection of paths listed in the Path Manager as a `Tree` object.
   * - :meth:`Viewer3D.getTrees`
     - :class:`Viewer3D`
     - ``List[Any]``
     - Returns all trees added to this viewer.
   * - :meth:`Annotation3D.getType`
     - :class:`Annotation3D`
     - ``str``
     - Gets the type of this annotation.
   * - :meth:`IOUtils.getType`
     - :class:`IOUtils`
     - ``Any``
     - Classifies a file from its name alone (case-insensitive). The file is not accessed
   * - :meth:`SNT.getUI`
     - :class:`SNT`
     - ``SNTUI``
     - Gets the main UI.
   * - :meth:`SNTService.getUI`
     - :class:`SNTService`
     - ``SNTUI``
     - Returns a reference to SNT's UI.
   * - :meth:`AllenCompartment.getUUID`
     - :class:`AllenCompartment`
     - ``Any``
     - No description available
   * - :meth:`Path.getUnfitted`
     - :class:`Path`
     - ``Path``
     - Gets the original (unfitted) path that this path is a fitted version of.
   * - :meth:`SNTUtils.getUniquelySuffixedFile`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`SNTUtils.getUniquelySuffixedTifFile`
     - :class:`SNTUtils`
     - ``str``
     - No description available
   * - :meth:`BoundingBox.getUnit`
     - :class:`BoundingBox`
     - ``str``
     - Gets the length unit of voxel spacing
   * - :meth:`ConvexHullAnalyzer.getUnit`
     - :class:`ConvexHullAnalyzer`
     - ``str``
     - Returns the physical unit associated with the specified metric.
   * - :meth:`MultiTreeStatistics.getUnit`
     - :class:`MultiTreeStatistics`
     - ``str``
     - No description available
   * - :meth:`PathStatistics.getUnit`
     - :class:`PathStatistics`
     - ``str``
     - No description available
   * - :meth:`TreeStatistics.getUnit`
     - :class:`TreeStatistics`
     - ``str``
     - Returns the physical unit associated with the specified metric. This is the single source of truth for metric units:...
   * - :meth:`SeedOverlay.getUnknownConfidenceColor`
     - :class:`SeedOverlay`
     - ``Any``
     - No description available
   * - :meth:`Path.getUnscaledNodes`
     - :class:`Path`
     - ``List[Any]``
     - No description available
   * - :meth:`PointInImage.getUnscaledPoint`
     - :class:`PointInImage`
     - ``Any``
     - Converts the coordinates of this point into pixel units if this point is associated with a Path.
   * - :meth:`SWCPoint.getUnscaledPoint`
     - :class:`SWCPoint`
     - ``Any``
     - No description available
   * - :meth:`Path.getUseFitted`
     - :class:`Path`
     - ``bool``
     - Gets whether the fitted 'flavor' of this Path is in use.
   * - :meth:`SNTPrefs.getUseNativeFileChooser`
     - :class:`SNTPrefs`
     - ``bool``
     - Gets whether SNT's open/save dialogs should use the OS native file dialogs (FlatLaf's `SystemFileChooser`) instead of...
   * - :meth:`SNT.getUseSubVolumeStats`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`ArraySearchImage.getValue`
     - :class:`ArraySearchImage`
     - ``Any``
     - No description available
   * - :meth:`ListSearchImage.getValue`
     - :class:`ListSearchImage`
     - ``Any``
     - No description available
   * - :meth:`MapSearchImage.getValue`
     - :class:`MapSearchImage`
     - ``Any``
     - No description available
   * - :meth:`NodeProfiler.getValues`
     - :class:`NodeProfiler`
     - ``Any``
     - Gets the profile for the specified path as a map of lists of pixel intensities (profile indices as keys)
   * - :meth:`PathProfiler.getValues`
     - :class:`PathProfiler`
     - ``Dict[str, Any]``
     - Gets the profile for the specified path as a map of lists, with distances (or indices) stored under `X_VALUES`...
   * - :meth:`LinearProfileStats.getVariance`
     - :class:`LinearProfileStats`
     - ``float``
     - No description available
   * - :meth:`PCAnalyzer.getVariancePercentages`
     - :class:`PCAnalyzer`
     - ``List[float]``
     - Computes the variance percentages for an array of principal axes. This is a convenience method that returns the...
   * - :meth:`NeuroMorphoLoader.getVersion`
     - :class:`NeuroMorphoLoader`
     - ``Any``
     - Gets the version of the SWC files to be retrieved
   * - :meth:`Path.getVersionInUse`
     - :class:`Path`
     - ``Path``
     - Returns the version of this path that is in use, i.e., the one that is displayed and analyzed: its fitted flavor if...
   * - :meth:`PathAndFillManager.getVersionInUse`
     - :class:`PathAndFillManager`
     - ``Path``
     - Returns the version of a path that is in use, i.e., the one that is displayed and analyzed: its fitted flavor if...
   * - :meth:`AnnotationGraph.getVertexColor`
     - :class:`AnnotationGraph`
     - ``Any``
     - No description available
   * - :meth:`DirectedWeightedGraph.getVertexColor`
     - :class:`DirectedWeightedGraph`
     - ``Any``
     - No description available
   * - :meth:`SNTGraph.getVertexColor`
     - :class:`SNTGraph`
     - ``Any``
     - No description available
   * - :meth:`AnnotationGraph.getVertexColorRGBMap`
     - :class:`AnnotationGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`DirectedWeightedGraph.getVertexColorRGBMap`
     - :class:`DirectedWeightedGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`SNTGraph.getVertexColorRGBMap`
     - :class:`SNTGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`AnnotationGraph.getVertexValue`
     - :class:`AnnotationGraph`
     - ``float``
     - No description available
   * - :meth:`DirectedWeightedGraph.getVertexValue`
     - :class:`DirectedWeightedGraph`
     - ``float``
     - No description available
   * - :meth:`SNTGraph.getVertexValue`
     - :class:`SNTGraph`
     - ``float``
     - No description available
   * - :meth:`AnnotationGraph.getVertexValueMap`
     - :class:`AnnotationGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`DirectedWeightedGraph.getVertexValueMap`
     - :class:`DirectedWeightedGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`SNTGraph.getVertexValueMap`
     - :class:`SNTGraph`
     - ``Dict[str, Any]``
     - No description available
   * - :meth:`OBJMesh.getVertices`
     - :class:`OBJMesh`
     - ``List[Any]``
     - Returns the mesh vertices.
   * - :meth:`TracerCanvas.getViewPort`
     - :class:`TracerCanvas`
     - ``BoundingBox``
     - No description available
   * - :meth:`Bvv.getViewer`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`Bdv.getViewerCanvas`
     - :class:`Bdv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getViewerCanvas`
     - :class:`Bvv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`BookmarkManager.getViewerDialogPanel`
     - :class:`BookmarkManager`
     - ``Any``
     - Returns the floating dialog for viewer mode, creating it on first call.
   * - :meth:`Bdv.getViewerFrame`
     - :class:`Bdv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getViewerFrame`
     - :class:`Bvv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bdv.getViewerHeight`
     - :class:`Bdv`
     - ``int``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getViewerHeight`
     - :class:`Bvv`
     - ``int``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bdv.getViewerPanel`
     - :class:`Bdv`
     - ``Any``
     - Returns the BDV display panel. Unlike BVV, BDV uses a `ViewerPanel` (orthographic slice viewer).
   * - :meth:`Bvv.getViewerPanel`
     - :class:`Bvv`
     - ``Any``
     - No description available
   * - :meth:`Bdv.getViewerTransform`
     - :class:`Bdv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getViewerTransform`
     - :class:`Bvv`
     - ``Any``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bdv.getViewerWidth`
     - :class:`Bdv`
     - ``int``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.getViewerWidth`
     - :class:`Bvv`
     - ``int``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Annotation3D.getVolume`
     - :class:`Annotation3D`
     - ``float``
     - No description available
   * - :meth:`Fill.getVolume`
     - :class:`Fill`
     - ``float``
     - Returns the Fill volume. It assumes that the volume is just the number of sub-threshold nodes multiplied by x_spacing *...
   * - :meth:`OBJMesh.getVolume`
     - :class:`OBJMesh`
     - ``float``
     - Gets the volume of this mesh.
   * - :meth:`AutoTraceConfig.getWarnings`
     - :class:`AutoTraceConfig`
     - ``List[Any]``
     - No description available
   * - :meth:`MultiTreeStatistics.getWidth`
     - :class:`MultiTreeStatistics`
     - ``float``
     - No description available
   * - :meth:`PathStatistics.getWidth`
     - :class:`PathStatistics`
     - ``float``
     - No description available
   * - :meth:`SNT.getWidth`
     - :class:`SNT`
     - ``int``
     - No description available
   * - :meth:`TreeStatistics.getWidth`
     - :class:`TreeStatistics`
     - ``float``
     - Returns the width of the `BoundingBox` box of the tree being measured
   * - :meth:`GrowthAnalyzer.getWindowSizeFraction`
     - :class:`GrowthAnalyzer`
     - ``float``
     - No description available
   * - :meth:`SNTPrefs.getWorkspaceDir`
     - :class:`SNTPrefs`
     - ``str``
     - No description available
   * - :meth:`SNT.getWorldOriginOffset`
     - :class:`SNT`
     - ``List[float]``
     - No description available
   * - :meth:`BiSearchNode.getX`
     - :class:`BiSearchNode`
     - ``int``
     - No description available
   * - :meth:`DefaultSearchNode.getX`
     - :class:`DefaultSearchNode`
     - ``int``
     - No description available
   * - :meth:`PointInImage.getX`
     - :class:`PointInImage`
     - ``float``
     - No description available
   * - :meth:`SNTPoint.getX`
     - :class:`SNTPoint`
     - ``float``
     - No description available
   * - :meth:`SWCPoint.getX`
     - :class:`SWCPoint`
     - ``float``
     - No description available
   * - :meth:`SearchNode.getX`
     - :class:`SearchNode`
     - ``int``
     - No description available
   * - :meth:`SeedPoint.getX`
     - :class:`SeedPoint`
     - ``float``
     - No description available
   * - :meth:`Path.getXUnscaled`
     - :class:`Path`
     - ``int``
     - Returns the unscaled X position of a node.
   * - :meth:`Path.getXUnscaledDouble`
     - :class:`Path`
     - ``float``
     - No description available
   * - :meth:`LinearProfileStats.getXValues`
     - :class:`LinearProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`NormalizedProfileStats.getXValues`
     - :class:`NormalizedProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`PolarProfileStats.getXValues`
     - :class:`PolarProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`ShollStats.getXValues`
     - :class:`ShollStats`
     - ``List[float]``
     - No description available
   * - :meth:`PathProfiler.getXYPlot`
     - :class:`PathProfiler`
     - ``Any``
     - Gets the plot profile as an `PlotService` plot. It is recommended to call...
   * - :meth:`ImgUtils.getXYZCImage`
     - :class:`ImgUtils`
     - ``Any``
     - Gets a 4D (X, Y, Z, C) view of the `ImagePlus` at the current time frame, retaining all channels. This is useful for...
   * - :meth:`AllenUtils.getXYZLabels`
     - :class:`AllenUtils`
     - ``List[str]``
     - No description available
   * - :meth:`VFBUtils.getXYZLabels`
     - :class:`VFBUtils`
     - ``List[str]``
     - No description available
   * - :meth:`ZBAtlasUtils.getXYZLabels`
     - :class:`ZBAtlasUtils`
     - ``List[str]``
     - No description available
   * - :meth:`BiSearchNode.getY`
     - :class:`BiSearchNode`
     - ``int``
     - No description available
   * - :meth:`DefaultSearchNode.getY`
     - :class:`DefaultSearchNode`
     - ``int``
     - No description available
   * - :meth:`PointInImage.getY`
     - :class:`PointInImage`
     - ``float``
     - No description available
   * - :meth:`SNTPoint.getY`
     - :class:`SNTPoint`
     - ``float``
     - No description available
   * - :meth:`SWCPoint.getY`
     - :class:`SWCPoint`
     - ``float``
     - No description available
   * - :meth:`SearchNode.getY`
     - :class:`SearchNode`
     - ``int``
     - No description available
   * - :meth:`SeedPoint.getY`
     - :class:`SeedPoint`
     - ``float``
     - No description available
   * - :meth:`Path.getYUnscaled`
     - :class:`Path`
     - ``int``
     - Returns the unscaled Y position of a node.
   * - :meth:`Path.getYUnscaledDouble`
     - :class:`Path`
     - ``float``
     - No description available
   * - :meth:`LinearProfileStats.getYValues`
     - :class:`LinearProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`NormalizedProfileStats.getYValues`
     - :class:`NormalizedProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`PolarProfileStats.getYValues`
     - :class:`PolarProfileStats`
     - ``List[float]``
     - No description available
   * - :meth:`ShollStats.getYValues`
     - :class:`ShollStats`
     - ``List[float]``
     - No description available
   * - :meth:`BiSearchNode.getZ`
     - :class:`BiSearchNode`
     - ``int``
     - No description available
   * - :meth:`DefaultSearchNode.getZ`
     - :class:`DefaultSearchNode`
     - ``int``
     - No description available
   * - :meth:`PointInImage.getZ`
     - :class:`PointInImage`
     - ``float``
     - No description available
   * - :meth:`SNTPoint.getZ`
     - :class:`SNTPoint`
     - ``float``
     - No description available
   * - :meth:`SWCPoint.getZ`
     - :class:`SWCPoint`
     - ``float``
     - No description available
   * - :meth:`SearchNode.getZ`
     - :class:`SearchNode`
     - ``int``
     - No description available
   * - :meth:`SeedPoint.getZ`
     - :class:`SeedPoint`
     - ``float``
     - No description available
   * - :meth:`OneMinusErf.getZFudge`
     - :class:`OneMinusErf`
     - ``float``
     - No description available
   * - :meth:`Path.getZUnscaled`
     - :class:`Path`
     - ``int``
     - Returns the unscaled Z position of a node.
   * - :meth:`Path.getZUnscaledDouble`
     - :class:`Path`
     - ``float``
     - No description available
   * - :meth:`SNT.getZYXZ`
     - :class:`SNT`
     - ``List[Any]``
     - No description available
   * - :meth:`BookmarkManager.hasBookmarks`
     - :class:`BookmarkManager`
     - ``bool``
     - Returns whether any bookmarks exist.
   * - :meth:`ShollTable.hasContext`
     - :class:`ShollTable`
     - ``bool``
     - No description available
   * - :meth:`Path.hasCustomColor`
     - :class:`Path`
     - ``bool``
     - Assesses whether a custom color has been assigned to this Path.
   * - :meth:`DelineationsManager.hasDelineationLabels`
     - :class:`DelineationsManager`
     - ``bool``
     - Checks if the given tree has any delineation labels.
   * - :meth:`BoundingBox.hasDimensions`
     - :class:`BoundingBox`
     - ``bool``
     - No description available
   * - :meth:`Profile.hasExtraMeasurement`
     - :class:`Profile`
     - ``bool``
     - No description available
   * - :meth:`OBJMesh.hasFileColor`
     - :class:`OBJMesh`
     - ``bool``
     - Returns whether the color of this mesh was defined in the material (.mtl) file associated with the imported .obj file.
   * - :meth:`Bdv.hasMarkerManager`
     - :class:`Bdv`
     - ``bool``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.hasMarkerManager`
     - :class:`Bvv`
     - ``bool``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`ImgUtils.hasN5ZarrMetadata`
     - :class:`ImgUtils`
     - ``bool``
     - Checks whether a local directory has the root metadata of an N5 or Zarr (v2/v3) container, i.e., whether it can be...
   * - :meth:`Path.hasNodeAnnotations`
     - :class:`Path`
     - ``bool``
     - Assesses whether the nodes of this path have been assigned `BrainAnnotation`s.
   * - :meth:`Path.hasNodeColors`
     - :class:`Path`
     - ``bool``
     - Checks whether any nodes have custom colors assigned.
   * - :meth:`Path.hasNodeHemisphereFlags`
     - :class:`Path`
     - ``bool``
     - Assesses whether the nodes of this path have been assigned hemisphere flags.
   * - :meth:`Path.hasNodeValues`
     - :class:`Path`
     - ``bool``
     - Assesses whether the nodes of this path have been assigned an array of values
   * - :meth:`Profile.hasPoints`
     - :class:`Profile`
     - ``bool``
     - No description available
   * - :meth:`Path.hasRadii`
     - :class:`Path`
     - ``bool``
     - Checks whether the nodes of this path have been assigned defined thickness.
   * - :meth:`PathManagerUI.hasTags`
     - :class:`PathManagerUI`
     - ``bool``
     - return true if the path name contains any tag delimiters ({ or [).
   * - :meth:`Path.hasTangents`
     - :class:`Path`
     - ``bool``
     - Checks whether any nodes have tangent vectors defined.
   * - :meth:`SNTTable.hasUnsavedData`
     - :class:`SNTTable`
     - ``bool``
     - Checks if the table has unsaved data. Returns true if the table contains data and has been modified since the last save...
   * - :meth:`ShollTable.hasUnsavedData`
     - :class:`ShollTable`
     - ``bool``
     - No description available
   * - :meth:`SNTService.hasUnsavedPaths`
     - :class:`SNTService`
     - ``bool``
     - Checks whether SNT holds paths that have not been saved.
   * - :meth:`ImgUtils.hasXYZLeading`
     - :class:`ImgUtils`
     - ``bool``
     - Returns whether the first three axes of an image are X, Y and Z (in that order)
   * - :meth:`AllenCompartment.hashCode`
     - :class:`AllenCompartment`
     - ``int``
     - No description available
   * - :meth:`BiSearchNode.hashCode`
     - :class:`BiSearchNode`
     - ``int``
     - No description available
   * - :meth:`BoundingBox.hashCode`
     - :class:`BoundingBox`
     - ``int``
     - No description available
   * - :meth:`DefaultSearchNode.hashCode`
     - :class:`DefaultSearchNode`
     - ``int``
     - No description available
   * - :meth:`InsectBrainCompartment.hashCode`
     - :class:`InsectBrainCompartment`
     - ``int``
     - No description available
   * - :meth:`PointInImage.hashCode`
     - :class:`PointInImage`
     - ``int``
     - No description available
   * - :meth:`Profile.hashCode`
     - :class:`Profile`
     - ``int``
     - No description available
   * - :meth:`SNTColor.hashCode`
     - :class:`SNTColor`
     - ``int``
     - No description available
   * - :meth:`SWCPoint.hashCode`
     - :class:`SWCPoint`
     - ``int``
     - No description available
   * - :meth:`Viewer3D.hashCode`
     - :class:`Viewer3D`
     - ``int``
     - No description available
   * - :meth:`SNTService.isActive`
     - :class:`SNTService`
     - ``bool``
     - Gets whether SNT is running.
   * - :meth:`Viewer3D.isActive`
     - :class:`Viewer3D`
     - ``bool``
     - Checks whether this instance is currently active
   * - :meth:`Path.isActiveVersion`
     - :class:`Path`
     - ``bool``
     - Checks if this version of the path is currently being used for display/analysis.
   * - :meth:`DiskBackedGWDTTracer.isAllowVoxelGap`
     - :class:`DiskBackedGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`GWDTTracer.isAllowVoxelGap`
     - :class:`GWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`SparseGWDTTracer.isAllowVoxelGap`
     - :class:`SparseGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`TreeUtils.isAncestorOf`
     - :class:`TreeUtils`
     - ``bool``
     - Checks if 'potentialAncestor' is an ancestor of 'potentialDescendant'. This traverses up the parent chain from...
   * - :meth:`Tree.isAnnotated`
     - :class:`Tree`
     - ``bool``
     - Checks if the nodes of this Tree have been assigned `BrainAnnotation`s (neuropil labels).
   * - :meth:`SNT.isAstarEnabled`
     - :class:`SNT`
     - ``bool``
     - Checks if A* search is enabled
   * - :meth:`Viewer3D.isAutoDetectAnimationAxis`
     - :class:`Viewer3D`
     - ``bool``
     - Returns whether automatic rotation axis detection is enabled.
   * - :meth:`DiskBackedGWDTTracer.isAutoFilter`
     - :class:`DiskBackedGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`GWDTTracer.isAutoFilter`
     - :class:`GWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`SparseGWDTTracer.isAutoFilter`
     - :class:`SparseGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`ImgUtils.isBinary`
     - :class:`ImgUtils`
     - ``bool``
     - No description available
   * - :meth:`ImpUtils.isBinary`
     - :class:`ImpUtils`
     - ``bool``
     - No description available
   * - :meth:`LabelsToSeeds.isBinaryMask`
     - :class:`LabelsToSeeds`
     - ``bool``
     - No description available
   * - :meth:`SNTUI.isBusy`
     - :class:`SNTUI`
     - ``bool``
     - Assesses whether SNT is in the middle of an operation that importing data (e.g., through drag-and-drop) could corrupt:...
   * - :meth:`SNTPrefs.isBvvCachePromptSuppressed`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`BvvUtils.isCachePromptSuppressed`
     - :class:`BvvUtils`
     - ``bool``
     - No description available
   * - :meth:`NodeProfiler.isCanceled`
     - :class:`NodeProfiler`
     - ``bool``
     - No description available
   * - :meth:`PathProfiler.isCanceled`
     - :class:`PathProfiler`
     - ``bool``
     - No description available
   * - :meth:`WekaModelLoader.isCanceled`
     - :class:`WekaModelLoader`
     - ``bool``
     - No description available
   * - :meth:`SNTPrefs.isCanvasAutoActivationEnabled`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`AllenCompartment.isChildOf`
     - :class:`AllenCompartment`
     - ``bool``
     - Assesses if this annotation is a child of a specified compartment.
   * - :meth:`InsectBrainCompartment.isChildOf`
     - :class:`InsectBrainCompartment`
     - ``bool``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`Annotation3D.isColorCodeAllowed`
     - :class:`Annotation3D`
     - ``bool``
     - No description available
   * - :meth:`SNTChart.isCombined`
     - :class:`SNTChart`
     - ``bool``
     - Checks if this chart is part of a multi-panel montage
   * - :meth:`Path.isConnectedTo`
     - :class:`Path`
     - ``bool``
     - No description available
   * - :meth:`SNTUtils.isContextSet`
     - :class:`SNTUtils`
     - ``bool``
     - No description available
   * - :meth:`Viewer3D.isDarkModeOn`
     - :class:`Viewer3D`
     - ``bool``
     - Checks if scene is being rendered under dark or light background.
   * - :meth:`FlyCircuitLoader.isDatabaseAvailable`
     - :class:`FlyCircuitLoader`
     - ``bool``
     - Checks whether a connection to the FlyCircuit database can be established.
   * - :meth:`InsectBrainLoader.isDatabaseAvailable`
     - :class:`InsectBrainLoader`
     - ``bool``
     - Checks whether a connection to the Insect Brain Database can be established.
   * - :meth:`MouseLightLoader.isDatabaseAvailable`
     - :class:`MouseLightLoader`
     - ``bool``
     - Checks whether a connection to the MouseLight database can be established.
   * - :meth:`MouseLightQuerier.isDatabaseAvailable`
     - :class:`MouseLightQuerier`
     - ``bool``
     - Checks whether a connection to the MouseLight database can be established.
   * - :meth:`NeuroMorphoLoader.isDatabaseAvailable`
     - :class:`NeuroMorphoLoader`
     - ``bool``
     - Checks whether a connection to the NeuroMorpho database can be established.
   * - :meth:`RemoteSWCLoader.isDatabaseAvailable`
     - :class:`RemoteSWCLoader`
     - ``bool``
     - No description available
   * - :meth:`VFBUtils.isDatabaseAvailable`
     - :class:`VFBUtils`
     - ``bool``
     - Checks whether a connection to the Virtual Fly Brain database can be established.
   * - :meth:`ZBAtlasUtils.isDatabaseAvailable`
     - :class:`ZBAtlasUtils`
     - ``bool``
     - Checks whether a connection to the FishAtlas database can be established.
   * - :meth:`Path.isDeFactoPath`
     - :class:`Path`
     - ``bool``
     - Single source of truth for the "should this fitted-version path be treated as redundant/standalone" decision used...
   * - :meth:`PathAndFillManager.isDeFactoPath`
     - :class:`PathAndFillManager`
     - ``bool``
     - Single source of truth (manager-bound convenience over `Path.isDeFactoPath(Collection)`) for whether `p` should be...
   * - :meth:`SNTUtils.isDebugMode`
     - :class:`SNTUtils`
     - ``bool``
     - Assesses if SNT is running in debug mode
   * - :meth:`TreeUtils.isDescendantOf`
     - :class:`TreeUtils`
     - ``bool``
     - Checks if 'potentialDescendant' is a descendant of 'potentialAncestor'. This is equivalent to checking if...
   * - :meth:`ImpUtils.isDisplayCanvas`
     - :class:`ImpUtils`
     - ``bool``
     - Checks whether an image is a placeholder canvas
   * - :meth:`Bdv.isDisposed`
     - :class:`Bdv`
     - ``bool``
     - No description available
   * - :meth:`Bvv.isDisposed`
     - :class:`Bvv`
     - ``bool``
     - No description available
   * - :meth:`Bdv.isEditModeEnabled`
     - :class:`Bdv`
     - ``bool``
     - No description available
   * - :meth:`Bvv.isEditModeEnabled`
     - :class:`Bvv`
     - ``bool``
     - No description available
   * - :meth:`SNT.isEditModeEnabled`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`Profile.isEmpty`
     - :class:`Profile`
     - ``bool``
     - No description available
   * - :meth:`SeedOverlay.isEmpty`
     - :class:`SeedOverlay`
     - ``bool``
     - No description available
   * - :meth:`Tree.isEmpty`
     - :class:`Tree`
     - ``bool``
     - Checks if this Tree is empty.
   * - :meth:`PlausibilityMonitor.isEnabled`
     - :class:`PlausibilityMonitor`
     - ``bool``
     - No description available
   * - :meth:`SNTChart.isEqualized`
     - :class:`SNTChart`
     - ``bool``
     - Checks if the axes of the underlying XY plot are equalized. Returns true if both X and Y axes use the same scale.
   * - :meth:`TracerCanvas.isEventsDisabled`
     - :class:`TracerCanvas`
     - ``bool``
     - No description available
   * - :meth:`MultiTreeStatistics.isExactMetricMatch`
     - :class:`MultiTreeStatistics`
     - ``bool``
     - The group is 3D if any of its (non-empty) trees is
   * - :meth:`PathStatistics.isExactMetricMatch`
     - :class:`PathStatistics`
     - ``bool``
     - No description available
   * - :meth:`TreeStatistics.isExactMetricMatch`
     - :class:`TreeStatistics`
     - ``bool``
     - Checks if 'fuzzy matching' of metrics is disabled for this instance.
   * - :meth:`SNTPrefs.isFastCropMaterializationEnabled`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`Path.isFittedVersionOfAnotherPath`
     - :class:`Path`
     - ``bool``
     - Checks if this Path is a fitted version of another path.
   * - :meth:`SNTChart.isGMMDistributionVisible`
     - :class:`SNTChart`
     - ``bool``
     - Gets whether the GMM distribution curve is being overlaid over histogram frequencies
   * - :meth:`SNTChart.isGridlinesVisible`
     - :class:`SNTChart`
     - ``bool``
     - No description available
   * - :meth:`BigDataUtils.isHdf5LockingFailure`
     - :class:`BigDataUtils`
     - ``bool``
     - Checks if `t`, or any of its causes, is a `BigDataUtils.Hdf5LockingException`
   * - :meth:`IOUtils.isImageFile`
     - :class:`IOUtils`
     - ``bool``
     - Checks if a file is a core image, based on its extension only. See `IOUtils.FileType.IMAGE`
   * - :meth:`TreeUtils.isInSubtree`
     - :class:`TreeUtils`
     - ``bool``
     - Checks if 'target' is in the subtree rooted at 'root'. This traverses down through all descendants of root.
   * - :meth:`Profile.isIntDensityProfile`
     - :class:`Profile`
     - ``bool``
     - No description available
   * - :meth:`MultiTreeColorMapper.isIntegerScale`
     - :class:`MultiTreeColorMapper`
     - ``bool``
     - No description available
   * - :meth:`NodeColorMapper.isIntegerScale`
     - :class:`NodeColorMapper`
     - ``bool``
     - No description available
   * - :meth:`TreeColorMapper.isIntegerScale`
     - :class:`TreeColorMapper`
     - ``bool``
     - No description available
   * - :meth:`Viewer2D.isIntegerScale`
     - :class:`Viewer2D`
     - ``bool``
     - No description available
   * - :meth:`TracerCanvas.isJustNearSlices`
     - :class:`TracerCanvas`
     - ``bool``
     - No description available
   * - :meth:`ImgUtils.isLabelImage`
     - :class:`ImgUtils`
     - ``bool``
     - Checks whether a `RandomAccessibleInterval` appears to be a label image, using a default maximum of 500 classes.
   * - :meth:`PlausibilityMonitor.isLastUpdateFromLiveCheck`
     - :class:`PlausibilityMonitor`
     - ``bool``
     - No description available
   * - :meth:`AllenUtils.isLeftHemisphere`
     - :class:`AllenUtils`
     - ``bool``
     - No description available
   * - :meth:`SNTChart.isLegendVisible`
     - :class:`SNTChart`
     - ``bool``
     - No description available
   * - :meth:`BvvMultiSource.isLiveSync`
     - :class:`BvvMultiSource`
     - ``bool``
     - No description available
   * - :meth:`ImpUtils.isMaterializedCrop`
     - :class:`ImpUtils`
     - ``bool``
     - Checks whether an image is a materialized crop of a streamed volume.
   * - :meth:`SNT.isMaterializedCrop`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`AllenCompartment.isMeshAvailable`
     - :class:`AllenCompartment`
     - ``bool``
     - Checks whether a mesh is known to be available for this compartment.
   * - :meth:`InsectBrainCompartment.isMeshAvailable`
     - :class:`InsectBrainCompartment`
     - ``bool``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`Viewer3D.isMeshBackfaceCull`
     - :class:`Viewer3D`
     - ``bool``
     - Returns whether backface culling is enabled for OBJ meshes.
   * - :meth:`ImgUtils.isMultiChannelRGB`
     - :class:`ImgUtils`
     - ``bool``
     - Checks if an ImgPlus appears to be a multi-channel RGB image (3 channels of 8-bit data, not packed ARGB).
   * - :meth:`NeurolucidaImporter.isNeurolucidaXML`
     - :class:`NeurolucidaImporter`
     - ``bool``
     - Checks whether the given input stream starts with Neurolucida XML content. The stream must support...
   * - :meth:`MultiTreeColorMapper.isNodeMapping`
     - :class:`MultiTreeColorMapper`
     - ``bool``
     - No description available
   * - :meth:`TreeColorMapper.isNodeMapping`
     - :class:`TreeColorMapper`
     - ``bool``
     - No description available
   * - :meth:`Viewer2D.isNodeMapping`
     - :class:`Viewer2D`
     - ``bool``
     - No description available
   * - :meth:`SNTChart.isNormDistributionVisible`
     - :class:`SNTChart`
     - ``bool``
     - Gets whether a normal distribution curve is being overlaid over histogram frequencies
   * - :meth:`SNT.isOnlySelectedPathsVisible`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`Bdv.isOpen`
     - :class:`Bdv`
     - ``bool``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`Bvv.isOpen`
     - :class:`Bvv`
     - ``bool``
     - Description copied from class: `AbstractBigViewer`
   * - :meth:`SNTUI.isOtherBigViewerEditing`
     - :class:`SNTUI`
     - ``bool``
     - No description available
   * - :meth:`SNTChart.isOutlineVisible`
     - :class:`SNTChart`
     - ``bool``
     - Checks if the plot outline is visible. Returns true if the plot's border outline is currently visible.
   * - :meth:`DiskBackedGWDTTracer.isParallelBranchPruneEnabled`
     - :class:`DiskBackedGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`GWDTTracer.isParallelBranchPruneEnabled`
     - :class:`GWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`SparseGWDTTracer.isParallelBranchPruneEnabled`
     - :class:`SparseGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`AllenCompartment.isParentOf`
     - :class:`AllenCompartment`
     - ``bool``
     - Assesses if this annotation is the parent of the specified compartment.
   * - :meth:`InsectBrainCompartment.isParentOf`
     - :class:`InsectBrainCompartment`
     - ``bool``
     - Description copied from interface: `BrainAnnotation`
   * - :meth:`DiskBackedGWDTTracer.isPathFittingEnabled`
     - :class:`DiskBackedGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`GWDTTracer.isPathFittingEnabled`
     - :class:`GWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`SparseGWDTTracer.isPathFittingEnabled`
     - :class:`SparseGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`Bdv.isPathInProgress`
     - :class:`Bdv`
     - ``bool``
     - No description available
   * - :meth:`Bvv.isPathInProgress`
     - :class:`Bvv`
     - ``bool``
     - No description available
   * - :meth:`SNT.isPathInProgress`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`ImpUtils.isPointVisible`
     - :class:`ImpUtils`
     - ``bool``
     - Checks if a given point (in image coordinates) is currently visible in an image
   * - :meth:`Path.isPrimary`
     - :class:`Path`
     - ``bool``
     - Checks if this Path is root.
   * - :meth:`LinearProfileStats.isPrimaryBranchesInferred`
     - :class:`LinearProfileStats`
     - ``bool``
     - No description available
   * - :meth:`SNTChart.isQuartilesVisible`
     - :class:`SNTChart`
     - ``bool``
     - Gets whether quartile markers (Q1, Median, Q3) are being overlaid over histogram frequencies
   * - :meth:`ImgUtils.isRGB`
     - :class:`ImgUtils`
     - ``bool``
     - Checks if an ImgPlus contains packed RGB data (ARGBType).
   * - :meth:`SNTUtils.isReachable`
     - :class:`SNTUtils`
     - ``bool``
     - Checks for whether `url`'s host can be reached, meant to be called before a real download/stream attempt (e.g.,...
   * - :meth:`SNTUI.isReady`
     - :class:`SNTUI`
     - ``bool``
     - Assesses whether the UI is blocked.
   * - :meth:`PointInImage.isReal`
     - :class:`PointInImage`
     - ``bool``
     - No description available
   * - :meth:`SWCPoint.isReal`
     - :class:`SWCPoint`
     - ``bool``
     - No description available
   * - :meth:`IOUtils.isReconstructionEntry`
     - :class:`IOUtils`
     - ``bool``
     - Whether a zip entry may be a reconstruction file: by name, and not hidden/macOS resource-fork debris
   * - :meth:`IOUtils.isReconstructionFile`
     - :class:`IOUtils`
     - ``bool``
     - Checks if a file is a reconstruction file. Apart from the extension-only check, XML files are recognized as Neurolucida...
   * - :meth:`IOUtils.isReconstructionZip`
     - :class:`IOUtils`
     - ``bool``
     - Checks if a zip archive holds reconstruction files (and no ROIs). See `sniffZip(File, int)`
   * - :meth:`BigDataUtils.isRemoteUrl`
     - :class:`BigDataUtils`
     - ``bool``
     - Whether `path` is a remote URL (e.g. `https://.../dataset.ome.zarr`, `s3://bucket/key`, `gs://bucket/key`) rather than...
   * - :meth:`ImageParser2D.isRetrieveIntDensitiesSet`
     - :class:`ImageParser2D`
     - ``bool``
     - No description available
   * - :meth:`ImageParser3D.isRetrieveIntDensitiesSet`
     - :class:`ImageParser3D`
     - ``bool``
     - No description available
   * - :meth:`Viewer3D.isSNTInstance`
     - :class:`Viewer3D`
     - ``bool``
     - Checks whether this instance is SNT's Reconstruction Viewer.
   * - :meth:`IOUtils.isSWCEntry`
     - :class:`IOUtils`
     - ``bool``
     - Whether a zip entry is a SWC file: by name, and not hidden/macOS resource-fork debris
   * - :meth:`IOUtils.isSWCFile`
     - :class:`IOUtils`
     - ``bool``
     - Checks if a file has an SWC extension, i.e., .swc or .eswc (extended SWC, which holds extra columns that are ignored on...
   * - :meth:`PointInImage.isSameLocation`
     - :class:`PointInImage`
     - ``bool``
     - No description available
   * - :meth:`SWCPoint.isSameLocation`
     - :class:`SWCPoint`
     - ``bool``
     - No description available
   * - :meth:`SNTPrefs.isSaveCompressedTraces`
     - :class:`SNTPrefs`
     - ``bool``
     - Checks if traces should be saved in compressed format.
   * - :meth:`SNTPrefs.isSaveWinLocations`
     - :class:`SNTPrefs`
     - ``bool``
     - Checks if window locations should be saved and restored.
   * - :meth:`Viewer3D.isScaleBarDisplayed`
     - :class:`Viewer3D`
     - ``bool``
     - Checks whether the scale bar is being displayed.
   * - :meth:`BoundingBox.isScaled`
     - :class:`BoundingBox`
     - ``bool``
     - Checks whether this BoundingBox is spatially calibrated, i.e., if voxel spacing has been specified
   * - :meth:`SNTPrefs.isScrollDiameterEnabled`
     - :class:`SNTPrefs`
     - ``bool``
     - No description available
   * - :meth:`SNT.isSecondaryDataAvailable`
     - :class:`SNT`
     - ``bool``
     - Assesses if the 'secondary image' has been loaded into memory. Note that while some tracer Threads will load the image...
   * - :meth:`Path.isSelected`
     - :class:`Path`
     - ``bool``
     - No description available
   * - :meth:`PathAndFillManager.isSelected`
     - :class:`PathAndFillManager`
     - ``bool``
     - Checks if a Path is currently selected in the GUI.
   * - :meth:`SeedOverlay.isSelected`
     - :class:`SeedOverlay`
     - ``bool``
     - No description available
   * - :meth:`SNT.isShowOnlyActiveCTposPaths`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`ImageParser3D.isSkipSingleVoxels`
     - :class:`ImageParser3D`
     - ``bool``
     - No description available
   * - :meth:`TreeParser.isSkipSomaticSegments`
     - :class:`TreeParser`
     - ``bool``
     - No description available
   * - :meth:`SNTPrefs.isSomaDisplayTriangle`
     - :class:`SNTPrefs`
     - ``bool``
     - Sets whether single-node paths tagged as are rendered w/ triangular shape.
   * - :meth:`SNT.isSpacingKnownFromSource`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`BigDataUtils.isSpimDataXml`
     - :class:`BigDataUtils`
     - ``bool``
     - Checks whether a file is a BigDataViewer dataset descriptor (i.e., its root element is `SpimData`). Only the first few...
   * - :meth:`Viewer3D.isSplitDendritesFromAxons`
     - :class:`Viewer3D`
     - ``bool``
     - Checks whether axons and dendrites of imported Trees are set to be imported as separated objects.
   * - :meth:`SNTUtils.isStandaloneContext`
     - :class:`SNTUtils`
     - ``bool``
     - Returns whether the current context was self-initialized by SNT (i.e., no host application like ImageJ/Fiji provided...
   * - :meth:`SNT.isStreamMode`
     - :class:`SNT`
     - ``bool``
     - Returns whether this session is running in stream mode ("SNT Stream"), i.e., without access to a full in-core...
   * - :meth:`SNTService.isStreamMode`
     - :class:`SNTService`
     - ``bool``
     - Gets whether SNT is currently running in Stream mode ("SNT Stream"), i.e., tethered to a streamed dataset...
   * - :meth:`SNTTable.isSummarized`
     - :class:`SNTTable`
     - ``bool``
     - Checks if the table contains summary statistics. Returns true if the table has been summarized with statistical...
   * - :meth:`ShollTable.isSummarized`
     - :class:`ShollTable`
     - ``bool``
     - No description available
   * - :meth:`SNT.isTracingActive`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`Bdv.isTracingEnabled`
     - :class:`Bdv`
     - ``bool``
     - No description available
   * - :meth:`Bvv.isTracingEnabled`
     - :class:`Bvv`
     - ``bool``
     - No description available
   * - :meth:`SNT.isTracingOnSecondaryImageActive`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`SNT.isTracingPaused`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`SNT.isTreeIsolationActive`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`SNTColor.isTypeDefined`
     - :class:`SNTColor`
     - ``bool``
     - Checks if an SWC type has been defined.
   * - :meth:`GrowthAnalyzer.isUseAbsoluteWindowSize`
     - :class:`GrowthAnalyzer`
     - ``bool``
     - No description available
   * - :meth:`GrowthAnalyzer.isUseGlobalThresholds`
     - :class:`GrowthAnalyzer`
     - ``bool``
     - No description available
   * - :meth:`ShollPlot.isUsingCumulativeFrequencies`
     - :class:`ShollPlot`
     - ``bool``
     - No description available
   * - :meth:`MultiTreeStatistics.isValid`
     - :class:`MultiTreeStatistics`
     - ``bool``
     - No description available
   * - :meth:`PathStatistics.isValid`
     - :class:`PathStatistics`
     - ``bool``
     - No description available
   * - :meth:`TreeStatistics.isValid`
     - :class:`TreeStatistics`
     - ``bool``
     - Checks whether this tree is topologically valid, i.e., contains only one root and no loops.
   * - :meth:`DiskBackedGWDTTracer.isVerbose`
     - :class:`DiskBackedGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`GWDTTracer.isVerbose`
     - :class:`GWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`SparseGWDTTracer.isVerbose`
     - :class:`SparseGWDTTracer`
     - ``bool``
     - No description available
   * - :meth:`ImpUtils.isVirtualStack`
     - :class:`ImpUtils`
     - ``bool``
     - No description available
   * - :meth:`BookmarkManager.isVisible`
     - :class:`BookmarkManager`
     - ``bool``
     - Returns whether this manager's markers are currently rendered in the big-viewer's shared...
   * - :meth:`SeedOverlay.isVisible`
     - :class:`SeedOverlay`
     - ``bool``
     - No description available
   * - :meth:`ShollPlot.isVisible`
     - :class:`ShollPlot`
     - ``bool``
     - No description available
   * - :meth:`SNT.isZoomAllPanesDisabled`
     - :class:`SNT`
     - ``bool``
     - No description available
   * - :meth:`GrowthAnalyzer.setAbsoluteWindowSize`
     - :class:`GrowthAnalyzer`
     - ``None``
     - No description available
   * - :meth:`PolarProfileStats.setAngleStepSize`
     - :class:`PolarProfileStats`
     - ``None``
     - No description available
   * - :meth:`SNTChart.setFontSize`
     - :class:`SNTChart`
     - ``None``
     - Sets the font size for this chart.
   * - :meth:`Viewer3D.setFrameSize`
     - :class:`Viewer3D`
     - ``None``
     - Resizes the viewer to the specified dimensions. Useful when generating scene animations programmatically. Does nothing...
   * - :meth:`DiskBackedGWDTTracer.setMinBranchIntensityLength`
     - :class:`DiskBackedGWDTTracer`
     - ``None``
     - No description available
   * - :meth:`GWDTTracer.setMinBranchIntensityLength`
     - :class:`GWDTTracer`
     - ``None``
     - No description available
   * - :meth:`SparseGWDTTracer.setMinBranchIntensityLength`
     - :class:`SparseGWDTTracer`
     - ``None``
     - No description available
   * - :meth:`GrowthAnalyzer.setMinPathLength`
     - :class:`GrowthAnalyzer`
     - ``None``
     - No description available
   * - :meth:`DiskBackedGWDTTracer.setMinSegmentLength`
     - :class:`DiskBackedGWDTTracer`
     - ``None``
     - No description available
   * - :meth:`GWDTTracer.setMinSegmentLength`
     - :class:`GWDTTracer`
     - ``None``
     - No description available
   * - :meth:`SparseGWDTTracer.setMinSegmentLength`
     - :class:`SparseGWDTTracer`
     - ``None``
     - No description available
   * - :meth:`ShollOverlay.setPointsSize`
     - :class:`ShollOverlay`
     - ``None``
     - No description available
   * - :meth:`Viewer2D.setPreferredSize`
     - :class:`Viewer2D`
     - ``None``
     - Sets the preferred size of the plot to a constant value.
   * - :meth:`BinaryTracer.setPruneByLength`
     - :class:`BinaryTracer`
     - ``None``
     - No description available
   * - :meth:`Annotation3D.setSize`
     - :class:`Annotation3D`
     - ``None``
     - Sets the annotation width.
   * - :meth:`DiskBackedGWDTTracer.setSmoothWindowSize`
     - :class:`DiskBackedGWDTTracer`
     - ``None``
     - No description available
   * - :meth:`GWDTTracer.setSmoothWindowSize`
     - :class:`GWDTTracer`
     - ``None``
     - No description available
   * - :meth:`SparseGWDTTracer.setSmoothWindowSize`
     - :class:`SparseGWDTTracer`
     - ``None``
     - No description available
   * - :meth:`Path.setSpineOrVaricosityCount`
     - :class:`Path`
     - ``None``
     - Sets the number of spines or varicosities associated with this path.
   * - :meth:`TreeParser.setStepSize`
     - :class:`TreeParser`
     - ``None``
     - No description available
   * - :meth:`GrowthAnalyzer.setUseAbsoluteWindowSize`
     - :class:`GrowthAnalyzer`
     - ``None``
     - No description available
   * - :meth:`BvvMultiSource.size`
     - :class:`BvvMultiSource`
     - ``int``
     - No description available
   * - :meth:`ConvexHull2D.size`
     - :class:`ConvexHull2D`
     - ``float``
     - Description copied from class: `AbstractConvexHull`
   * - :meth:`ConvexHull3D.size`
     - :class:`ConvexHull3D`
     - ``float``
     - Description copied from class: `AbstractConvexHull`
   * - :meth:`Path.size`
     - :class:`Path`
     - ``int``
     - Returns the number of nodes of this path
   * - :meth:`PathAndFillManager.size`
     - :class:`PathAndFillManager`
     - ``int``
     - Returns the number of Paths in the PathAndFillManager list.
   * - :meth:`Profile.size`
     - :class:`Profile`
     - ``int``
     - No description available
   * - :meth:`SearchImageStack.size`
     - :class:`SearchImageStack`
     - ``int``
     - No description available
   * - :meth:`SeedOverlay.size`
     - :class:`SeedOverlay`
     - ``int``
     - No description available
   * - :meth:`Tree.size`
     - :class:`Tree`
     - ``int``
     - Retrieves the number of paths in this tree.
   * - :meth:`Profile.stepSize`
     - :class:`Profile`
     - ``float``
     - No description available
   * - :meth:`SeedOverlay.visibleSize`
     - :class:`SeedOverlay`
     - ``int``
     - No description available

----

*Filtered index generated on 2026-11-29 22:39:43*