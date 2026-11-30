# SNT inventory: 5.0.90

Generated 2026-11-29T22:28:48 from `org.morphonets:SNT:5.0.90`

## Coverage by package

| package | public | curated | extended | missing | skipped | unloadable |
|---|---|---|---|---|---|---|
| . | 52 | 22 | 10 | 20 | 0 | 1 |
| ..analysis | 45 | 22 | 10 | 13 | 0 | 0 |
| ..analysis.curation | 35 | 3 | 2 | 30 | 0 | 0 |
| ..analysis.detection | 8 | 5 | 0 | 3 | 0 | 0 |
| ..analysis.graph | 11 | 4 | 7 | 0 | 0 | 0 |
| ..analysis.growth | 10 | 2 | 1 | 7 | 0 | 0 |
| ..analysis.sholl | 4 | 3 | 1 | 0 | 0 | 0 |
| ..analysis.sholl.gui | 3 | 3 | 0 | 0 | 0 | 0 |
| ..analysis.sholl.math | 8 | 4 | 1 | 3 | 0 | 0 |
| ..analysis.sholl.parsers | 6 | 3 | 3 | 0 | 0 | 0 |
| ..annotation | 9 | 6 | 3 | 0 | 0 | 0 |
| ..event | 2 | 0 | 0 | 2 | 0 | 0 |
| ..filter | 5 | 3 | 2 | 0 | 0 | 0 |
| ..gui | 89 | 0 | 0 | 89 | 0 | 0 |
| ..gui.cmds | 68 | 0 | 0 | 0 | 68 | 0 |
| ..hyperpanes | 3 | 0 | 0 | 3 | 0 | 0 |
| ..io | 15 | 8 | 3 | 4 | 0 | 0 |
| ..plugin | 48 | 0 | 0 | 0 | 48 | 0 |
| ..plugin.ij1 | 2 | 0 | 0 | 0 | 2 | 0 |
| ..seed | 13 | 5 | 4 | 4 | 0 | 0 |
| ..tracing | 13 | 8 | 4 | 1 | 0 | 0 |
| ..tracing.artist | 5 | 4 | 1 | 0 | 0 | 0 |
| ..tracing.auto | 34 | 10 | 3 | 21 | 0 | 0 |
| ..tracing.auto.gwdt | 4 | 3 | 1 | 0 | 0 | 0 |
| ..tracing.cost | 6 | 4 | 2 | 0 | 0 | 0 |
| ..tracing.heuristic | 3 | 3 | 0 | 0 | 0 | 0 |
| ..tracing.image | 9 | 5 | 1 | 3 | 0 | 0 |
| ..util | 54 | 14 | 13 | 27 | 0 | 0 |
| ..viewer | 33 | 10 | 5 | 18 | 0 | 0 |
| ..viewer.geditor | 12 | 0 | 0 | 12 | 0 | 0 |
| **total** | 609 | 154 | 77 | 260 | 118 | 1 |

## Missing from PySNT (public, not skipped)

- `.`: FillConverter_ResultType, FillManagerUI_State, Fill_Node, MultiPathTracerCanvas_Entry, PathAndFillManager_AllPointsIterator, PathAndFillManager_ImportProgressListener, PathAndFillManager_NodeRef, PathNodeEditor_Result, Path_PathNode, SNTUtils_BackgroundTask, SNTUtils_HeapInfo, SNT_CostType, SNT_FilterType, SNT_HeuristicType, SNT_MaterializedCrop, SNT_SearchImageType, SNT_SearchSettingsSnapshot, SNT_SearchType, SNT_VoxelBounds, SeedManager_Detector
- `..analysis`: CandidatePathMetrics_Metric, CandidatePathMetrics_Metric_Kind, CircularModels_Domain, CircularModels_VonMisesFit, MultiSpectralRefiner_Parameters, NodeCollector_Projection, PCAnalyzer_PrincipalAxis, PeripathDetector, PeripathDetector_Config, PeripathDetector_Detection, ProfileProcessor_Metric, ProfileProcessor_Shape, TreeAnalyzer
- `..analysis.curation`: CurationHistograms_Side, CurationTags_Partition, PlausibilityCalibrator_CalibrationResult, PlausibilityCalibrator_CheckSummary, PlausibilityCheck_BoundaryProximity, PlausibilityCheck_BranchAngle, PlausibilityCheck_BundledPaths, PlausibilityCheck_ConstantRadii, PlausibilityCheck_Crossovers, PlausibilityCheck_DeepCheck, PlausibilityCheck_DirectionContinuity, PlausibilityCheck_ImpactKind, PlausibilityCheck_IntensityValley, PlausibilityCheck_InterForkDistance, PlausibilityCheck_InvalidRadius, PlausibilityCheck_LiveCheck, PlausibilityCheck_Measurements, PlausibilityCheck_RadiusContinuity, PlausibilityCheck_RadiusJumps, PlausibilityCheck_RadiusMonotonicity, PlausibilityCheck_Severity, PlausibilityCheck_SignalQuality, PlausibilityCheck_SomaDistance, PlausibilityCheck_TerminalBranchLength, PlausibilityCheck_TerminalNearAncestor, PlausibilityCheck_TortuosityConsistency, PlausibilityCheck_UncertainTerminal, PlausibilityCheck_Warning, PlausibilityCheck_ZExtentRatio, PlausibilityMonitor_WarningListener
- `..analysis.detection`: AlongPathDetector_Config, LabelProximityDetector_Config, PeripathDetector_Config
- `..analysis.growth`: GrowthAnalysisResults_GrowthSummaryStatistics, GrowthAnalysisResults_NeuriteSelectionCriterion, GrowthAnalyzer_ElongationEvent, GrowthAnalyzer_GrowthPhase, GrowthAnalyzer_GrowthPhaseType, GrowthAnalyzer_RetractionEvent, GrowthAnalyzer_TimePoint
- `..analysis.sholl.math`: PolarProfileStats_PolarPeak, PolarProfileStats_Report, ShollStats_DataMode
- `..event`: SNTEvent, SNTListener
- `..gui`: AutoTraceWizard, CalloutManager, CheckboxSpinner, CollapsiblePanel, ColorChangedListener, ColorChooserButton, ColorMenu, ComponentMover, ContextMenuCommand, ContextMenuCommand_Labels, CostPalette, CostPalette_Listener, DemoRunner, DemoRunner_Demo, EnhancedGenericDialog, FileChooser, FileDrop, FileDrop_Listener, FileInspector, FileInspector_Budget, FileInspector_Item, FileInspector_Kind, FileInspector_Result, FilePicker, GuiUtils, GuiUtils_Buttons, GuiUtils_Buttons_OptionsButton, GuiUtils_Buttons_StackedButton, GuiUtils_ChoiceAction, GuiUtils_Colors, GuiUtils_Fields, GuiUtils_LAF, GuiUtils_Lists, GuiUtils_MenuItems, GuiUtils_Notices, GuiUtils_Notices_PendingNotice, GuiUtils_Panels, GuiUtils_ScrollPanes, GuiUtils_SplitPanes, GuiUtils_Tables, GuiUtils_Tables_BarCellRenderer, GuiUtils_Tables_BestCellRenderer, GuiUtils_Tables_DetachableTable, GuiUtils_Text, GuiUtils_Toolbars, GuiUtils_Trees, GuiUtils_VisitingZoom, GuiUtils_Windows, GuidedTutorial, GuidedTutorial_Step, IconActionableMenuItem, IconFactory, IconFactory_GLYPH, MaterializeRegionDialog, MeasureUI, NodeEditCommand, NodeEditCommand_MenuState, OntologyBrowser, OntologyBrowser_AllenCCFRenderer, OntologyBrowser_OntologyTab, PaletteOptions, PathManagerUISearchableBar, SNTCommandFinder, SNTEditorPane, SNTInterpreterPane, SNTInterpreterWindow, SNTPromptPane, SNTREPL, SNTSearchableBar, SWCExportDialog, SWCImportDialog, ScriptInstaller, ScriptRecorder, SearchField, SeedDetectionWizard, SigmaPalette, SigmaPaletteListener, SomaPalette, SomaPalette_Listener, SomaPalette_Params, StepWizard, StepWizard_Action, StepWizard_Step, TagChips, TagUtils, TipPalette, TipPalette_Listener, TipPalette_ParseOptions, XYZFieldsPanel
- `..hyperpanes`: MultiDThreePanes, MultiDThreePanesCanvas, PaneOwner
- `..io`: InsectBrainLoader_NeuronInfo, NeuroMorphoLoader_Version, RemoteRetriever, RemoteRetriever_ProgressListener
- `..seed`: SeedOverlay_ColorMode, SeedOverlay_CsvHeaderException, SeedOverlay_CsvImportResult, SeedOverlay_SeedOverlayListener
- `..tracing`: BiSearchNode_State
- `..tracing.auto`: AbstractGWDTTracer_WaypointBiasSource, AutoTraceTrainer, AutoTraceTrainer_Result, AutoTracer_SeedRole, ImageProbe, ImageProbe_Result, OccupancyMask, SavedTipDetection, SomaUtils_SomaResult, TipDetectionConfig, TipDetectionConfig_Evaluation, TipDetectionConfig_ScaleResponse, TipDetectionConfig_ScoreMapFactory, TipDetectionConfig_TipStatus, TipDetectionConfig_TrainingPaths, TipDetector, TipDetector_Coarse, TipFinder, TipFinder_Tip, TipTrainingPaths, TuftDetector_Type
- `..tracing.image`: SupplierUtil_ArraySearchImageSupplier, SupplierUtil_ListSearchImageSupplier, SupplierUtil_MapSearchImageSupplier
- `..util`: BigDataUtils_CalibratedSource, BigDataUtils_ChannelData, BigDataUtils_DatasetInfo, BigDataUtils_Geometry, BigDataUtils_Hdf5LockingException, BigDataUtils_LevelInfo, BigDataUtils_N5Sources, BundleDetector_Config, CloseableIterator, CrossoverFinder_Config, CrossoverFinder_CrossoverEvent, GLUtils_Info, IOUtils_FileType, IOUtils_ReconstructionFormat, IOUtils_ZipContents, ImgUtils_MaxProjection, ImgUtils_OmeZarrCalibration, ImgUtils_SliceResult, ImpUtils_CropMetadata, MeshUtils_Material, SNTDoctor, SNTDoctor_Report, SNTDoctor_Result, SNTDoctor_Status, TreeUtils_EndpointClusterAnalysis, TreeUtils_EndpointMatch, UpdateChecker
- `..viewer`: AbstractBigViewer_AnnotationOverlay, AbstractBigViewer_MarkMode, AbstractBigViewer_PathRenderingOptions, AbstractBigViewer_PathRenderingOptions_Style, AbstractBigViewer_RecenterStrategy, BdvRegionSelector, BvvRegionSelector, BvvUtils_RenderQuality, Bvv_AnnotationOverlay, FigureUtils, Keyframe_SourceDisplay, RegionSelector, UnmixEngine_Host, Viewer3D_AnimationMode, Viewer3D_ManagerPanel, Viewer3D_RotationAxis, Viewer3D_ViewMode, ViewerMaterializer
- `..viewer.geditor`: AnnotationGraphAdapter, AnnotationGraphComponent, GraphEditor, SNTGraphAdapter, SNTGraphComponent, SNTPseudographAdapter, SNTPseudographComponent, TreeGraphAdapter, TreeGraphComponent, mxCircleLayoutGrouped, mxCircleLayoutScaled, mxCircleLayoutSorted

## Stale PySNT entries


## Deprecated types

- `..analysis.PeripathDetector_Config` 
- `..analysis.PeripathDetector_Detection` 
- `..analysis.PeripathDetector` Use {@link sc.fiji.snt.analysis.detection.PeripathDetector} instead. This class is retained for backward compatibility and delegates all calls to the new package.
- `..analysis.TreeAnalyzer` Use {@link TreeStatistics} instead
- `..gui.EnhancedGenericDialog` Only used by IJ1 plugins, which are being phased out.
- `..plugin.AnalyzerCmd` replaced by {@link sc.fiji.snt.gui.MeasureUI }

## Deprecated methods

### `..Path`
- `interpolateMissingRadii(DoublePredicate predicate, boolean apply)` Use {@link #sanitizeRadii(DoublePredicate, boolean)} instead
- `addDiscsTo3DViewer(Image3DUniverse univ, Color3f c, ImagePlus colorImage)` Legacy 3D Viewer support is deprecated. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `addDiscsTo3DViewer(Image3DUniverse univ, Color c, ImagePlus colorImage)` Legacy 3D Viewer support is deprecated. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `getStartJoinsPoint()` Use {@link #getBranchPoint()} instead. * <p> NB: Earlier versions of Simple Neurite Tracer allowed paths to connect at either the start point (getStartJoinsPoint()) or end-point (getStartJoinsPoint()). Useful for some applications but a huge headache to handle. </p>
- `getJunctionNodes()` use {@link #getBranchPoints()} instead
- `removeFrom3DViewer(Image3DUniverse univ)` This method is deprecated. Use newer 3D visualization methods instead.
- `addAsLinesTo3DViewer(Image3DUniverse univ, Color c, ImagePlus colorImage)` Legacy 3D Viewer support is deprecated. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `getPoint3fList()` Legacy 3D Viewer support is deprecated. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `getStartJoins()` use {@link #getParentPath()} instead
- `createCircles()` No longer needed - radii and tangents are now stored per-node
- `setStartJoin(Path parentPath, PointInImage branchPoint)` use {@link #setBranchFrom(Path, PointInImage)} instead
- `unsetStartJoin()` Use {@link #detachFromParent()} instead.
- `versionInUse()` Use {@link #isActiveVersion()} instead
- `addTo3DViewer(Image3DUniverse univ, Color c, ImagePlus colorImage)` This method is deprecated. Use newer 3D visualization methods instead.
- `addTo3DViewer(Image3DUniverse univ, Color3f c, ImagePlus colorImage)` This method is deprecated. Use newer 3D visualization methods instead.

### `..PathAndFillManager`
- `contentSelected(Content c)` Part of the legacy 3D Viewer listener interface. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `universeClosed()` Part of the legacy 3D Viewer listener interface. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `contentAdded(Content c)` Part of the legacy 3D Viewer listener interface. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `contentChanged(Content c)` Part of the legacy 3D Viewer listener interface. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `contentRemoved(Content c)` Part of the legacy 3D Viewer listener interface. Use {@link sc.fiji.snt.viewer.Bvv} instead.
- `canvasResized()` Part of the legacy 3D Viewer listener interface. Use {@link sc.fiji.snt.viewer.Bvv} instead.

### `..SNT`
- `showCorrespondencesTo(File tracesFile, Color c, double maxDistance)` The Legacy 3D Viewer is no longer supported and no replacement display is available. The correspondences themselves can still be computed with {@link PathAndFillManager#getCorrespondences(PathAndFillManager, double)}.
- `startHessian(String image, double sigma, double max, boolean wait)` Use {@link #startHessian(String, String, double[], double, double, String, int)} instead.

### `..SNTService`
- `demoTree()` 
- `getPlugin()` use {@link #getInstance()} instead
- `getAnalyzer(boolean selectedPathsOnly)` Use {@link #getStatistics(boolean)} instead
- `demoTreeImage()` Use {@link #demoImage(String)} with "fractal" instead.

### `..SNTUtils`
- `isReconstructionFile(File file)` Use {@link IOUtils#isReconstructionFile(File)} instead
- `isReconstructionFile(File file, boolean sniffXml)` Use {@link IOUtils#isReconstructionFile(File)} instead
- `getPluginInstance()` use {@link #getInstance()} instead

### `..Tree`
- `assignUniqueColors(Collection trees)` use {@link TreeUtils#assignUniqueColors(Collection)}
- `assignUniqueColors(Collection trees, String excludedHue)` use {@link TreeUtils#assignUniqueColors(Collection)}
- `downSample(double internodeSpacing)` Use {@link #downsample(double)} instead.

### `..analysis.PeripathDetector`
- `createTorusMask(Collection paths, ImagePlus output, Config cfg, double fillValue)` Use {@link sc.fiji.snt.analysis.detection.PeripathDetector#createTorusMask} instead.
- `createTorusMask(Collection paths, RandomAccessibleInterval output, Config cfg, double fillValue)` Use {@link sc.fiji.snt.analysis.detection.PeripathDetector#createTorusMask} instead.
- `detect(Collection paths, RandomAccessibleInterval img, Config cfg)` Use {@link sc.fiji.snt.analysis.detection.PeripathDetector#detect} instead.

### `..analysis.SNTChart`
- `setVisible(boolean b)` Use {@code getFrame().setVisible(boolean)} or {@link #show()} instead.

### `..analysis.TreeStatistics`
- `getMetrics()` Use {@link #getMetrics(String)} with "common" instead.

### `..analysis.graph.GraphUtils`
- `getSimplifiedGraph(DirectedWeightedGraph graph)` Use {@link DirectedWeightedGraph#getSimplifiedGraph()} instead.
- `createTree(Graph graph)` Use {@link DirectedWeightedGraph#getTree()} instead.
- `createGraph(Collection nodes, boolean assignDistancesToWeights)` Use {@link DirectedWeightedGraph#DirectedWeightedGraph(Collection, boolean)} instead.
- `createGraph(Tree tree)` Use {@link DirectedWeightedGraph#DirectedWeightedGraph(Collection, boolean)} instead.

### `..gui.cmds.FigCreatorCmd`
- `render(Collection trees, String renderOptions)` Use {@link FigureUtils#render(Collection, String)} instead.

### `..hyperpanes.MultiDThreePanesCanvas`
- `setCrosshairs(double x, double y, double z, boolean display)` Use {@link #updateCursor(double, double, double)} and {@link #setDrawCrosshairs(boolean)} instead.

### `..io.NeuroMorphoLoader`
- `enableSourceVersion(boolean enable)` use {@link #setVersion(Version)}

### `..plugin.StrahlerCmd`
- `getTable()` Use {@link #getSummaryTable()} instead

### `..tracing.auto.AbstractGWDTTracer`
- `setMinSegmentLengthVoxels(double lengthInVoxels)` Use {@link #setMinBranchIntensityLength(double)} instead.
- `setMinSegmentLength(double lengthInPhysicalUnits)` Use {@link #setMinBranchIntensityLength(double)} instead. Note: the physical-to-voxel conversion is not meaningful for this parameter since it is an intensity sum, not a distance.

### `..util.ImgUtils`
- `imgPlusToCalibration(ImgPlus imgPlus)` Use {@link #getCalibration(ImgPlus)} instead

### `..util.TreeToRaster`
- `rasterizeLabels()` Use {@link #rasterizePathLabels()} instead

### `..viewer.MultiViewer2D`
- `setLabel(String label)` 

### `..viewer.OBJMesh`
- `getLabel()` use {@link #label} instead

### `..viewer.Viewer2D`
- `showPlot()` Use {@link #show()} instead.
- `addTrees(Collection trees)` use {@link #add(Object)} instead
- `addTree(Tree tree)` Use {@link #add(Object)} instead

### `..viewer.Viewer3D`
- `addTrees(Collection trees, boolean assignUniqueColors)` use {@link #addTrees(Collection, String)} instead

## Classes that failed to load

- `..SciViewSNT_ShapeTree`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: graphics/scenery/Mesh

## Classes whose methods could not be reflected

- `..SciViewSNT`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: graphics/scenery/Node
- `..gui.DemoRunner`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: bvv/core/VolumeViewerFrame
- `..gui.EnhancedGenericDialog`: java.lang.VerifyError: java.lang.VerifyError: Bad type on operand stack
- `..viewer.Bvv`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: bvv/vistools/Bvv
- `..viewer.BvvMultiSource`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: bvv/vistools/BvvStackSource
- `..viewer.BvvRegionSelector`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: bvv/core/VolumeViewerPanel
- `..viewer.BvvUtils`: java.lang.NoClassDefFoundError: java.lang.NoClassDefFoundError: bvv/vistools/BvvOptions
