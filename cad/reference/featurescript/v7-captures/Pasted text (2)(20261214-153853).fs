FeatureScript 3149;
import(path : "onshape/std/geometry.fs", version : "3149.0");

annotation { "Default Units" : ["cubicMillimeter", "degree", "degreePerSecond", "footPoundForce", "hertz", "inchPerSecondSquared", "inchPound", "millimeter", "pound", "poundForce", "poundPerCubicInch", "poundPerSquareInch", "second", "squareMillimeter"] }
export function main()
{
    return build({});
}

export function build()
{
    return buildPrivate({});
}

export function build(configuration is map)
{
    return buildPrivate(configuration);
}

const buildPrivate = definePartStudio(function(context is Context, configuration is map, lookup is function)
    precondition
    {
    }
    {
        const id is Id = newId();
        annotation { 'unused' : true }
        var features = {};
        features.FiGpN2PQAWaXocU_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFiGpN2PQAWaXocU_0 = { "Uw0uAO0jHFoa.bottom" : [-2.3852447794681098E-18, -0.02500000000000001, -1.0, -1.2246467991473532E-16, -0.016000000000000007, 0.015999999999999997], "Uw0uAO0jHFoa.top" : [-7.806511225443694E-19, 0.025, -1.0, -1.2246467991473532E-16, -0.016000000000000007, 0.015999999999999997], "Uw0uAO0jHFoa.left" : [0.016, -0.006374500166806395, 6.123233995736767E-17, 1.0, -0.018625499833193608, 0.03137450016680639], "Uw0uAO0jHFoa.right" : [-0.016, -0.006374500166806392, 6.123233995736765E-17, 1.0, -0.018625499833193622, 0.03137450016680638], "Uw0uAO0jHFoa.middle" : [0.0, 0.0] };
                    {
                    }
                    var AOFMVCRGMBGlaG_query;
                    AOFMVCRGMBGlaG_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FiGpN2PQAWaXocU_0", { "sketchPlane" : qUnion([AOFMVCRGMBGlaG_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "Uw0uAO0jHFoa.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "Uw0uAO0jHFoa.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "Uw0uAO0jHFoa.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "Uw0uAO0jHFoa.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "Uw0uAO0jHFoa.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "Uw0uAO0jHFoa.middle", "localEntity1" : "Uw0uAO0jHFoa.top.start", "localEntity2" : "Uw0uAO0jHFoa.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "Uw0uAO0jHFoa.middle", "localEntity1" : "Uw0uAO0jHFoa.top.end", "localEntity2" : "Uw0uAO0jHFoa.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.top", "localSecond" : "Uw0uAO0jHFoa.left" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.bottom", "localSecond" : "Uw0uAO0jHFoa.top" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.left", "localSecond" : "Uw0uAO0jHFoa.right" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.top" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.bottom.start", "localSecond" : "Uw0uAO0jHFoa.left.start" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.bottom.end", "localSecond" : "Uw0uAO0jHFoa.right.start" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.top.start", "localSecond" : "Uw0uAO0jHFoa.left.end" });
                    }
                    {
                        skConstraint(sketch, "Uw0uAO0jHFoa.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.top.end", "localSecond" : "Uw0uAO0jHFoa.right.end" });
                    }
                    {
                        var UniVOFqchrYXjW_query;
                        UniVOFqchrYXjW_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "Uw0uAO0jHFoa.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.middle", "externalSecond" : qUnion([UniVOFqchrYXjW_query]) });
                    }
                    {
                        skConstraint(sketch, "Lez8Hy0UQV99", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(32 * millimeter), 'expression' : "32 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.31734686549974894, "labelDistance" : -0.05828671380503721 * meter });
                    }
                    {
                        skConstraint(sketch, "Q7XDRuIiqwZP", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.top", "direction" : DimensionDirection.MINIMUM, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6793204611987885, "labelDistance" : 0.030049066391096023 * meter, "driven" : true });
                    }
                    {
                        skConstraint(sketch, "pRaeGa9YnS7V", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "Uw0uAO0jHFoa.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(50 * millimeter), 'expression' : "50 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.44637416015879317, "labelDistance" : 0.043814949829193595 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFiGpN2PQAWaXocU_0);
                    skSolve(sketch);
                }
            };
        try(features.FiGpN2PQAWaXocU_0(id));
        features.F7wjNNjNEabjTUK_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var TCgSCzRtvGUXZq_query;
                    TCgSCzRtvGUXZq_query = qSketchRegion(id + "FiGpN2PQAWaXocU_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "F7wjNNjNEabjTUK_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([TCgSCzRtvGUXZq_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F7wjNNjNEabjTUK_0(id));
        features.FxrHpoZ2IUju9rR_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFxrHpoZ2IUju9rR_1 = { "FMLn7DxfSn5W.bottom" : [-0.021809913605270227, 0.008, 1.0, 0.0, 0.00180991360527024, 0.00880991360527024], "FMLn7DxfSn5W.top" : [-0.021809913605270227, 0.0025, 1.0, 0.0, 0.00180991360527024, 0.00880991360527024], "FMLn7DxfSn5W.left" : [-0.019999999999999987, 0.004102418624996079, 6.123233995736766E-17, -1.0, -0.003897581375003921, 0.0016024186249960792], "FMLn7DxfSn5W.right" : [-0.012999999999999987, 0.004102418624996081, 6.123233995736766E-17, -1.0, -0.003897581375003919, 0.001602418624996081] };
                    {
                    }
                    var ANlwIEEsEEcKsf_query;
                    ANlwIEEsEEcKsf_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$Uw0uAO0jHFoarightR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FxrHpoZ2IUju9rR_1", { "sketchPlane" : qUnion([ANlwIEEsEEcKsf_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "FMLn7DxfSn5W.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "FMLn7DxfSn5W.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "FMLn7DxfSn5W.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "FMLn7DxfSn5W.right", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.top", "localSecond" : "FMLn7DxfSn5W.left" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.bottom", "localSecond" : "FMLn7DxfSn5W.top" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.left", "localSecond" : "FMLn7DxfSn5W.right" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.top" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.bottom.start", "localSecond" : "FMLn7DxfSn5W.left.start" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.bottom.end", "localSecond" : "FMLn7DxfSn5W.right.start" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.top.start", "localSecond" : "FMLn7DxfSn5W.left.end" });
                    }
                    {
                        skConstraint(sketch, "FMLn7DxfSn5W.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.top.end", "localSecond" : "FMLn7DxfSn5W.right.end" });
                    }
                    {
                        var YlVuOQAgzItgjm_query;
                        YlVuOQAgzItgjm_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$Uw0uAO0jHFoarightR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                        var PedjlSgNpoSCGU_query;
                        PedjlSgNpoSCGU_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$Uw0uAO0jHFoatopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_EDGE",id);
                        skConstraint(sketch, "H32eHtyXezTP", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(YlVuOQAgzItgjm_query, PedjlSgNpoSCGU_query)]), "localSecond" : "FMLn7DxfSn5W.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -1.8074629278538399, "labelDistance" : -0.0037167253799794287 * meter });
                    }
                    {
                        skConstraint(sketch, "PVh50UBrTJgI", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.29814534796221936, "labelDistance" : 0.005517792260325612 * meter });
                    }
                    {
                        skConstraint(sketch, "CWTsvQYxTDyf", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "FMLn7DxfSn5W.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5.5 * millimeter), 'expression' : "5.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3099224603719009, "labelDistance" : -0.004549441848623459 * meter });
                    }
                    {
                        var QabOfIdAOsuqVY_query;
                        QabOfIdAOsuqVY_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1AQD1GCJqxBk1wWk9MgFRD1dAQxvr3BZ3ppTMe39t9+3b3ZR7AtpPmtg6560GlWnEu1KETVulLLKxA7tr7j2S3RnJ3DCkjC0LRWx7jDaYxptGez0AbdVAXcWqRHznrgAuQF6vsbbiaC8B/A/cBxwvMCziq1mrzWE4hYhhlJKU9oBtp7i9JNfeAVMjlrjsKIVGLhnqbLXoXH7rc5c5VGZk2/ffvIc5dqAK+wlm0zDHNSLbnEtovacvjwwCpeNkL7a5Oh1KnXiZaFNpafR48M58FLGQTNmWCFaxkFX91vdEYrG6e4D6c5Kd9Qgig7+ZomR+FffgERXgg8QmollthbMamUfHIOINkcq0prSkWRZ3tVrmjG/xjTVdJVgwtoU0+KPwC+UWRpA==",id);
                        var bBTcVnUiWBlzJd_query;
                        bBTcVnUiWBlzJd_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$Uw0uAO0jHFoarightR4R5R6R7S7$isStartTR8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "eTiDQPsB0bLq", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(QabOfIdAOsuqVY_query, bBTcVnUiWBlzJd_query)]), "localSecond" : "FMLn7DxfSn5W.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 2.4142196199314325, "labelDistance" : -0.009331876520445233 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFxrHpoZ2IUju9rR_1);
                    skSolve(sketch);
                }
            };
        try(features.FxrHpoZ2IUju9rR_1(id));
        features.FAn2F5ggT1mbmxW_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var iNAqbUXcQtTJdj_query;
                    iNAqbUXcQtTJdj_query = qSketchRegion(id + "FxrHpoZ2IUju9rR_1", true);
                    var gxMqxABiniAjQn_query;
                    gxMqxABiniAjQn_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "FAn2F5ggT1mbmxW_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([iNAqbUXcQtTJdj_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([gxMqxABiniAjQn_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FAn2F5ggT1mbmxW_1(id));
        features.FHwi8ZClqzzhhdA_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFHwi8ZClqzzhhdA_1 = { "4Y0vjFrDJZUw.0" : [-0.024499999999999997, 0.0045000000000000005, 0.0, -1.0, -0.002, 0.002000000000000001], "4Y0vjFrDJZUw.1" : [-0.02175, 0.0024999999999999996, 1.0, 0.0, -0.002749999999999999, 0.0027500000000000024], "4Y0vjFrDJZUw.2" : [-0.018999999999999996, 0.0045, 0.0, 1.0, -0.002, 0.002000000000000001], "4Y0vjFrDJZUw.3" : [-0.02175, 0.006500000000000001, -1.0, 0.0, -0.0027500000000000024, 0.002749999999999999], "4Y0vjFrDJZUw.0.offset" : [0.0, 0.0, 0.0, 0.0], "4Y0vjFrDJZUw.2.offset" : [0.0, 0.0, 0.0, 0.0], "4Y0vjFrDJZUw.1.offset" : [0.0, 0.0, 0.0, 0.0] };
                    {
                    }
                    var oQJGyOWrcNsUYI_query;
                    oQJGyOWrcNsUYI_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "FHwi8ZClqzzhhdA_1", { "sketchPlane" : qUnion([oQJGyOWrcNsUYI_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "4Y0vjFrDJZUw.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "4Y0vjFrDJZUw.1", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "4Y0vjFrDJZUw.2", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "4Y0vjFrDJZUw.3", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "4Y0vjFrDJZUw.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4Y0vjFrDJZUw.1.start", "localSecond" : "4Y0vjFrDJZUw.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "4Y0vjFrDJZUw.coi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4Y0vjFrDJZUw.3.end", "localSecond" : "4Y0vjFrDJZUw.0.start", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "4Y0vjFrDJZUw.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4Y0vjFrDJZUw.2.start", "localSecond" : "4Y0vjFrDJZUw.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "4Y0vjFrDJZUw.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4Y0vjFrDJZUw.3.start", "localSecond" : "4Y0vjFrDJZUw.2.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var buSuaykznscdyd_query;
                        buSuaykznscdyd_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var NBfQqwlxQESdXB_query;
                        NBfQqwlxQESdXB_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMLn7DxfSn5WbottomR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "4Y0vjFrDJZUw.distance", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(buSuaykznscdyd_query, NBfQqwlxQESdXB_query)]), "localSecond" : "4Y0vjFrDJZUw.3", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5, "labelDistance" : 1.0E-4 * meter, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var TmcPeGWbVcRiVN_query;
                        TmcPeGWbVcRiVN_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var OvKcMsmCEVBltT_query;
                        OvKcMsmCEVBltT_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMLn7DxfSn5WbottomR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        var vvGpicVlbtdXpw_query;
                        vvGpicVlbtdXpw_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var hwmYshXYlDRoQu_query;
                        hwmYshXYlDRoQu_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$FMLn7DxfSn5WleftR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "4Y0vjFrDJZUw.0.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "4Y0vjFrDJZUw.3", "localSecondOffset" : "4Y0vjFrDJZUw.0", "externalMaster" : qUnion([qCoEdge(TmcPeGWbVcRiVN_query, OvKcMsmCEVBltT_query)]), "externalSecond" : qUnion([qCoEdge(vvGpicVlbtdXpw_query, hwmYshXYlDRoQu_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var vxAUfqMprNJVQq_query;
                        vxAUfqMprNJVQq_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var LmMXxsEGCxXJaH_query;
                        LmMXxsEGCxXJaH_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMLn7DxfSn5WbottomR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        var ctMQjjlkZXXhKk_query;
                        ctMQjjlkZXXhKk_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var iZSUxSzycsyebt_query;
                        iZSUxSzycsyebt_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$FMLn7DxfSn5WrightR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "4Y0vjFrDJZUw.2.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "4Y0vjFrDJZUw.3", "localSecondOffset" : "4Y0vjFrDJZUw.2", "externalMaster" : qUnion([qCoEdge(vxAUfqMprNJVQq_query, LmMXxsEGCxXJaH_query)]), "externalSecond" : qUnion([qCoEdge(ctMQjjlkZXXhKk_query, iZSUxSzycsyebt_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var fVnrURQCnNjAFq_query;
                        fVnrURQCnNjAFq_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var fBVMVpYmwYdJgJ_query;
                        fBVMVpYmwYdJgJ_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMLn7DxfSn5WbottomR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        var vNGIagHpTVVWSP_query;
                        vNGIagHpTVVWSP_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfWIEDRTQZvQceyFCRIxrRAawhT/vkRneumMx/d2377dfVp68NYLfU18hhwoZcfrQlY9N1I1ETc8QInzH8murWBoCltKViQNNnmEdziNcBoe2AKUlpVs+KUL3PAl8RgH0RhprvZqyQH/DcwFHK0wK+AsO6P0fTmHkOIgI9t0BFQr9O0lKZcOkDJADKGJD/Gg1636cMj7Z7/QNEc/UottO37/tnFuQiWwV5yF6xynGckOTED3JczxfDdASna0QsmmmUXDiTXevlDGqNp6pi71qE9ndE45LeiRluwZOZMpGNU+wF24iJN5QPBg7OZsqBv6Y/g4CLElsRnIjhmuTUznYXHPuBjhxom9qspQXdTDPkeqxYPRfSloYVsKdrlV+AVOfpHY",id);
                        var CAMDdCyteboFXl_query;
                        CAMDdCyteboFXl_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$FMLn7DxfSn5WtopR4R5R6R7S7$isStartFR8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "4Y0vjFrDJZUw.1.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "4Y0vjFrDJZUw.3", "localSecondOffset" : "4Y0vjFrDJZUw.1", "externalMaster" : qUnion([qCoEdge(fVnrURQCnNjAFq_query, fBVMVpYmwYdJgJ_query)]), "externalSecond" : qUnion([qCoEdge(vNGIagHpTVVWSP_query, CAMDdCyteboFXl_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "41b0XV6CnEbd", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "4Y0vjFrDJZUw.3", "direction" : DimensionDirection.MINIMUM, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 2.4685381847531076, "labelDistance" : 0.0028032074107681767 * meter, "driven" : true });
                    }
                    {
                        skConstraint(sketch, "vdEGsSgsoIdc", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "4Y0vjFrDJZUw.0", "direction" : DimensionDirection.MINIMUM, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.391955488214825, "labelDistance" : 0.005378354513301455 * meter, "driven" : true });
                    }
                    skSetInitialGuess(sketch, initialGuessFHwi8ZClqzzhhdA_1);
                    skSolve(sketch);
                }
            };
        try(features.FHwi8ZClqzzhhdA_1(id));
        features.Faw2AhfsCN4VWON_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SEoQbOefNKQiOs_query;
                    SEoQbOefNKQiOs_query = qSketchRegion(id + "FHwi8ZClqzzhhdA_1", true);
                    var xgZMZpUNvRsPcu_query;
                    xgZMZpUNvRsPcu_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbY50GwceRR9RMFWySjmMvTJCIaYXQEKb47wsy00tnPO5+u9/rKfDgrZXmtvMYciBXjSgzVbTCKl1Fwgof7Zz/CL/VkqEpJJSsSexv0wjvcRzhODyyJWijClWJa+O74UtPLEBWVtnb8BUIwH8DcwFHa8wyuKjGajMuFxBS7HOSxD2ga2nukiQPHCC5jxhCkxmsOrOp9YdD3j/bpaEp+lFGJnWv/j3EuRPlwF4xDzcpjjnhRyah+ZL2dBkNkJydBqLdtppH3ZlV3iHT1upy8Exd6tEZndMFFTSjJ5qzZ+RMpmB1/QB34SrP9sGBB303F0vdcNaHD5LoOB6F2RhsCSu/clZeUXBUZmV3SJGucWdNm0ua9U2yA97zdHj8BS2Xjx8=",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "Faw2AhfsCN4VWON_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([SEoQbOefNKQiOs_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([xgZMZpUNvRsPcu_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Faw2AhfsCN4VWON_1(id));
        features.FeV8GODDtYkNd8M_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var sGxzuFJOPhscAW_query;
                    sGxzuFJOPhscAW_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMLn7DxfSn5WbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var VaDZCLpuqdEwcp_query;
                    VaDZCLpuqdEwcp_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMLn7DxfSn5WbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var igTyrivRuqyupR_query;
                    igTyrivRuqyupR_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$FMLn7DxfSn5WtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var kEwgRrGMOGsaqI_query;
                    kEwgRrGMOGsaqI_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxrHpoZ2IUju9rR_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$FMLn7DxfSn5WtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FAn2F5ggT1mbmxW_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var eaoNnVVSsWqEMp_query;
                    eaoNnVVSsWqEMp_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHwi8ZClqzzhhdA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$4Y0vjFrDJZUw1C0M5R4R5R6R7R8RaRbRcRdS-12.1$2R4R5R6R7R8CbA1S11.9$Faw2AhfsCN4VWON_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var tMZdaQCycOaJxv_query;
                    tMZdaQCycOaJxv_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHwi8ZClqzzhhdA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$4Y0vjFrDJZUw2C0M5R4R5R6R7R8RaRbRcRdS-12.1$3R4R5R6R7R8CbA1S11.9$Faw2AhfsCN4VWON_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var BNGqkgPLxyAnuW_query;
                    BNGqkgPLxyAnuW_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHwi8ZClqzzhhdA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$4Y0vjFrDJZUw0C0M5R4R5R6R7R8RaRbRcRdS-12.1$1R4R5R6R7R8CbA1S11.9$Faw2AhfsCN4VWON_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var RMMwhEikrthOXh_query;
                    RMMwhEikrthOXh_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHwi8ZClqzzhhdA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$4Y0vjFrDJZUw0C0M5R4R5R6R7R8RaRbRcRdS-12.1$3R4R5R6R7R8CbA1S11.9$Faw2AhfsCN4VWON_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "FeV8GODDtYkNd8M_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([sGxzuFJOPhscAW_query, VaDZCLpuqdEwcp_query, igTyrivRuqyupR_query, kEwgRrGMOGsaqI_query, eaoNnVVSsWqEMp_query, tMZdaQCycOaJxv_query, BNGqkgPLxyAnuW_query, RMMwhEikrthOXh_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FeV8GODDtYkNd8M_1(id));
        features.Fa27FJbVKo82twz_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFa27FJbVKo82twz_2 = { "1Q1HO68n1IWO.bottom" : [0.022618820062814942, 0.006999999999999998, 1.0, 1.8369701987210297E-16, -0.009618820062814937, -0.002618820062814938], "1Q1HO68n1IWO.top" : [0.022618820062814942, 0.0015, 1.0, 1.8369701987210297E-16, -0.009618820062814937, -0.002618820062814938], "1Q1HO68n1IWO.left" : [0.013000000000000005, 0.00418863470958195, 0.0, -1.0, -0.002811365290418047, 0.0026886347095819514], "1Q1HO68n1IWO.right" : [0.020000000000000004, 0.004188634709581951, 0.0, -1.0, -0.002811365290418047, 0.002688634709581951] };
                    {
                    }
                    var isbqxkqIWIQefE_query;
                    isbqxkqIWIQefE_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$Uw0uAO0jHFoaleftR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Sketch 22" }
                    var sketch = newSketch(context, id + "Fa27FJbVKo82twz_2", { "sketchPlane" : qUnion([isbqxkqIWIQefE_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2455_CURVE_PATTERN_FACE_SELECTION_TOOLTIP });
                    skLineSegment(sketch, "1Q1HO68n1IWO.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1Q1HO68n1IWO.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1Q1HO68n1IWO.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1Q1HO68n1IWO.right", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.top", "localSecond" : "1Q1HO68n1IWO.left" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.bottom", "localSecond" : "1Q1HO68n1IWO.top" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.left", "localSecond" : "1Q1HO68n1IWO.right" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.top" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.bottom.start", "localSecond" : "1Q1HO68n1IWO.left.start" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.bottom.end", "localSecond" : "1Q1HO68n1IWO.right.start" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.top.start", "localSecond" : "1Q1HO68n1IWO.left.end" });
                    }
                    {
                        skConstraint(sketch, "1Q1HO68n1IWO.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.top.end", "localSecond" : "1Q1HO68n1IWO.right.end" });
                    }
                    {
                        var CkOJWpAtVewqbN_query;
                        CkOJWpAtVewqbN_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$Uw0uAO0jHFoatopR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                        var VqphRoUvcyNkHN_query;
                        VqphRoUvcyNkHN_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$Uw0uAO0jHFoatopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_EDGE",id);
                        skConstraint(sketch, "9AObI9IXu6tr", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(CkOJWpAtVewqbN_query, VqphRoUvcyNkHN_query)]), "localSecond" : "1Q1HO68n1IWO.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.21747168232429623, "labelDistance" : -0.009832784031581533 * meter });
                    }
                    {
                        skConstraint(sketch, "JRdFcdv2QQ0V", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.568070622566968, "labelDistance" : 0.004996320642446745 * meter });
                    }
                    {
                        skConstraint(sketch, "01V99qdbtSO6", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "1Q1HO68n1IWO.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5.5 * millimeter), 'expression' : "5.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5064172392863545, "labelDistance" : 0.00811367151141167 * meter });
                    }
                    {
                        var DRevkzNlJxsVQn_query;
                        DRevkzNlJxsVQn_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$Uw0uAO0jHFoaleftR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                        var SfwWbzvnWcnmFx_query;
                        SfwWbzvnWcnmFx_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$Uw0uAO0jHFoaleftR4R5R6R7S7$isStartTR8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "crQf98V6EUis", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(DRevkzNlJxsVQn_query, SfwWbzvnWcnmFx_query)]), "localSecond" : "1Q1HO68n1IWO.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 2.094719545128089, "labelDistance" : 0.0023599471896886813 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFa27FJbVKo82twz_2);
                    skSolve(sketch);
                }
            };
        try(features.Fa27FJbVKo82twz_2(id));
        features.FmlAzwtGZiDmekA_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var GuYPZCVZsUfFoX_query;
                    GuYPZCVZsUfFoX_query = qSketchRegion(id + "Fa27FJbVKo82twz_2", true);
                    var JLNCaIvWAEejvV_query;
                    JLNCaIvWAEejvV_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    annotation { "Feature Name" : "Extrude 23" }
                    extrude(context, id + "FmlAzwtGZiDmekA_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([GuYPZCVZsUfFoX_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([JLNCaIvWAEejvV_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2455_CURVE_PATTERN_FACE_SELECTION_TOOLTIP });
                }
            };
        try(features.FmlAzwtGZiDmekA_2(id));
        features.Fpas0PADepje5rc_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFpas0PADepje5rc_3 = { "A6zmM6Bms5SP.0" : [0.013500000000000003, 0.004249999999999998, 0.0, -1.0, -0.0022499999999999994, 0.002249999999999999], "A6zmM6Bms5SP.1" : [0.016500000000000004, 0.001999999999999999, 1.0, 1.8586322956894359E-16, -0.003000000000000001, 0.002999999999999999], "A6zmM6Bms5SP.2" : [0.019500000000000003, 0.004249999999999999, 0.0, 1.0, -0.002249999999999999, 0.0022499999999999985], "A6zmM6Bms5SP.3" : [0.016500000000000004, 0.006499999999999997, -1.0, -1.2390881971262906E-16, -0.002999999999999999, 0.003000000000000001], "A6zmM6Bms5SP.2.offset" : [0.0, 0.0, 0.0, 0.0], "A6zmM6Bms5SP.0.offset" : [0.0, 0.0, 0.0, 0.0], "A6zmM6Bms5SP.1.offset" : [0.0, 0.0, 0.0, 0.0] };
                    {
                    }
                    var GYsfFcdORCwpNg_query;
                    GYsfFcdORCwpNg_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                    annotation { "Feature Name" : "Sketch 23" }
                    var sketch = newSketch(context, id + "Fpas0PADepje5rc_3", { "sketchPlane" : qUnion([GYsfFcdORCwpNg_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2455_CURVE_PATTERN_FACE_SELECTION_TOOLTIP });
                    skLineSegment(sketch, "A6zmM6Bms5SP.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "A6zmM6Bms5SP.1", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "A6zmM6Bms5SP.2", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "A6zmM6Bms5SP.3", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "A6zmM6Bms5SP.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "A6zmM6Bms5SP.1.start", "localSecond" : "A6zmM6Bms5SP.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "A6zmM6Bms5SP.coi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "A6zmM6Bms5SP.3.end", "localSecond" : "A6zmM6Bms5SP.0.start", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "A6zmM6Bms5SP.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "A6zmM6Bms5SP.2.start", "localSecond" : "A6zmM6Bms5SP.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "A6zmM6Bms5SP.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "A6zmM6Bms5SP.3.start", "localSecond" : "A6zmM6Bms5SP.2.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var GeiRdzcVOvAXHf_query;
                        GeiRdzcVOvAXHf_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var iffIqlIYCKOHGm_query;
                        iffIqlIYCKOHGm_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1Q1HO68n1IWObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "A6zmM6Bms5SP.distance", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(GeiRdzcVOvAXHf_query, iffIqlIYCKOHGm_query)]), "localSecond" : "A6zmM6Bms5SP.3", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5, "labelDistance" : 1.3E-4 * meter, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var QZJCyOACZjnTpm_query;
                        QZJCyOACZjnTpm_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var YgAwPVrFidHNVr_query;
                        YgAwPVrFidHNVr_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1Q1HO68n1IWObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        var PpmraLJvbFftdr_query;
                        PpmraLJvbFftdr_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var enhRvhScEqskfK_query;
                        enhRvhScEqskfK_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$1Q1HO68n1IWOrightR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "A6zmM6Bms5SP.2.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "A6zmM6Bms5SP.3", "localSecondOffset" : "A6zmM6Bms5SP.2", "externalMaster" : qUnion([qCoEdge(QZJCyOACZjnTpm_query, YgAwPVrFidHNVr_query)]), "externalSecond" : qUnion([qCoEdge(PpmraLJvbFftdr_query, enhRvhScEqskfK_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var dxNaqKHJvcyIsS_query;
                        dxNaqKHJvcyIsS_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var SmqMqbwOlXbRLC_query;
                        SmqMqbwOlXbRLC_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1Q1HO68n1IWObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        var EFRIdBKPRauSjA_query;
                        EFRIdBKPRauSjA_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var mIticSPuBnXbtw_query;
                        mIticSPuBnXbtw_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$1Q1HO68n1IWOleftR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "A6zmM6Bms5SP.0.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "A6zmM6Bms5SP.3", "localSecondOffset" : "A6zmM6Bms5SP.0", "externalMaster" : qUnion([qCoEdge(dxNaqKHJvcyIsS_query, SmqMqbwOlXbRLC_query)]), "externalSecond" : qUnion([qCoEdge(EFRIdBKPRauSjA_query, mIticSPuBnXbtw_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var OqxdwQNShVLTAu_query;
                        OqxdwQNShVLTAu_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var aqvwmZASFZwzxU_query;
                        aqvwmZASFZwzxU_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1Q1HO68n1IWObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        var sPBamJxjPqTqSA_query;
                        sPBamJxjPqTqSA_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrY50GAfExQtDUCpow7dgXJkiqGcVQOMfq1xd0pi+d8fFu9/Z292niweqkm8vCl8SB0rSqKsz2pNDYY6RQUbJw/iPZpdaSDCEVfMoT+pZHbMmSiCXhWo7BNmZrjurQUjd8WXhSgT6iwUt/NVHA/gbpAoumTBawMy3a5r4MIBSMZjxNOsDWurm95OXEAV5SIgkZ+BArZxS/Fu9zGzh4vubO2TQ6rbvv332cm1AJcs6ycJazJOPZWmpo9xo3u7sBXspNJ0RWZJb6wZHwj7SwiLbqPQtXeMIXIxEIJQqxEaV8Js5gCGjrB7gLB/2FDwgedN3sULih34WPach6khyBaSWqBmMRhMU94xji6kCvZ5x+mqjSe5o7tmY/2JxKLYq+JbrMe4VfY1uRQg==",id);
                        var aoKXNdGbzDeEAi_query;
                        aoKXNdGbzDeEAi_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1Q1HO68n1IWOtopR4R5R6R7S7$isStartFR8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "A6zmM6Bms5SP.1.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "A6zmM6Bms5SP.3", "localSecondOffset" : "A6zmM6Bms5SP.1", "externalMaster" : qUnion([qCoEdge(OqxdwQNShVLTAu_query, aqvwmZASFZwzxU_query)]), "externalSecond" : qUnion([qCoEdge(sPBamJxjPqTqSA_query, aoKXNdGbzDeEAi_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    skSetInitialGuess(sketch, initialGuessFpas0PADepje5rc_3);
                    skSolve(sketch);
                }
            };
        try(features.Fpas0PADepje5rc_3(id));
        features.FgiMibrbReIJrzB_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var ZVrXTaqfnNDMWN_query;
                    ZVrXTaqfnNDMWN_query = qSketchRegion(id + "Fpas0PADepje5rc_3", true);
                    var rhwUackBEVrwCT_query;
                    rhwUackBEVrwCT_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbY50mAuKRR9TUCjZh6tgLE0yqGYVQiGP11xdkppfOeNz9dr/XU+jC+1k115XLEQapW1EWen8WVpsqFlYEaIX/I9m1VhyNIWV0TpPgLY/JmiQxSaItn4Jp9F5X4tQGTvTSEQtQldX22n+FAsjfwB0g8ZzwAg66taYZlj5EjAQZTZMOMLVq7pJUhhioDBBHaOTBTODJ7LX4WBof28stxxfdqLTu1L/7OHciCXxJsmiRkySj2ZYraI/K7g6DASr5riNC72iRen6F6CYtjLWm7D0zh7nMYxPmM8EKtmOSPyM8GoM19QPcgZP6sg8OXOi6OVjmRF4XPkzj7XAUFUOwKczKU3C72Pmnjkt1DHJsavJjm7NUrOia5BuyzvL+8RdOAI6J",id);
                    annotation { "Feature Name" : "Extrude 24" }
                    extrude(context, id + "FgiMibrbReIJrzB_3", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ZVrXTaqfnNDMWN_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([rhwUackBEVrwCT_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2455_CURVE_PATTERN_FACE_SELECTION_TOOLTIP });
                }
            };
        try(features.FgiMibrbReIJrzB_3(id));
        features.FGbSz9RXoa8wNII_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var PvrTgOHTBHRNVI_query;
                    PvrTgOHTBHRNVI_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1Q1HO68n1IWObottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbSa$SWEPT_EDGE",id);
                    var oDVNKNvtMRAdBz_query;
                    oDVNKNvtMRAdBz_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1Q1HO68n1IWObottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbSa$SWEPT_EDGE",id);
                    var XfenvapogJARae_query;
                    XfenvapogJARae_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1Q1HO68n1IWOtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbSa$SWEPT_EDGE",id);
                    var tgfUPRmlJMjobK_query;
                    tgfUPRmlJMjobK_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fa27FJbVKo82twz_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1Q1HO68n1IWOtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FmlAzwtGZiDmekA_2opExtrudeRbSa$SWEPT_EDGE",id);
                    var bdFKMsxTtFxwIU_query;
                    bdFKMsxTtFxwIU_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fpas0PADepje5rc_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$A6zmM6Bms5SP0C0M5R4R5R6R7R8RaRbRcRdS-12.1$1R4R5R6R7R8CbA1S11.9$FgiMibrbReIJrzB_3opExtrudeRbSa$SWEPT_EDGE",id);
                    var ajEiarSOGCZhpb_query;
                    ajEiarSOGCZhpb_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fpas0PADepje5rc_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$A6zmM6Bms5SP1C0M5R4R5R6R7R8RaRbRcRdS-12.1$2R4R5R6R7R8CbA1S11.9$FgiMibrbReIJrzB_3opExtrudeRbSa$SWEPT_EDGE",id);
                    var THEWnnhJHKOkeY_query;
                    THEWnnhJHKOkeY_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fpas0PADepje5rc_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$A6zmM6Bms5SP2C0M5R4R5R6R7R8RaRbRcRdS-12.1$3R4R5R6R7R8CbA1S11.9$FgiMibrbReIJrzB_3opExtrudeRbSa$SWEPT_EDGE",id);
                    var PznDoVSqOwUQIE_query;
                    PznDoVSqOwUQIE_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fpas0PADepje5rc_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$A6zmM6Bms5SP0C0M5R4R5R6R7R8RaRbRcRdS-12.1$3R4R5R6R7R8CbA1S11.9$FgiMibrbReIJrzB_3opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 19" }
                    fillet(context, id + "FGbSz9RXoa8wNII_3", { "filletType" : FilletType.EDGE, "entities" : qUnion([PvrTgOHTBHRNVI_query, oDVNKNvtMRAdBz_query, XfenvapogJARae_query, tgfUPRmlJMjobK_query, bdFKMsxTtFxwIU_query, ajEiarSOGCZhpb_query, THEWnnhJHKOkeY_query, PznDoVSqOwUQIE_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2455_CURVE_PATTERN_FACE_SELECTION_TOOLTIP, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FGbSz9RXoa8wNII_3(id));
        features.FuN5RBc7dSNRGV3_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var TmzDKBCRjofejI_query;
                    TmzDKBCRjofejI_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var YvMrSmKMiHIGVo_query;
                    YvMrSmKMiHIGVo_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var ueErodSDcEpIKx_query;
                    ueErodSDcEpIKx_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$Uw0uAO0jHFoatopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var kTHCZPtvapeJsk_query;
                    kTHCZPtvapeJsk_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$Uw0uAO0jHFoatopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FuN5RBc7dSNRGV3_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([TmzDKBCRjofejI_query, YvMrSmKMiHIGVo_query, ueErodSDcEpIKx_query, kTHCZPtvapeJsk_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FuN5RBc7dSNRGV3_1(id));
        features.FHu4Omz15UNGsEI_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yEOlFUYnksfRcr_query;
                    yEOlFUYnksfRcr_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1AQD1GCJqxBk1wWk9MgFRD1dAQxvr3BZ3ppTMe39t9+3b3ZR7AtpPmtg6560GlWnEu1KETVulLLKxA7tr7j2S3RnJ3DCkjC0LRWx7jDaYxptGez0AbdVAXcWqRHznrgAuQF6vsbbiaC8B/A/cBxwvMCziq1mrzWE4hYhhlJKU9oBtp7i9JNfeAVMjlrjsKIVGLhnqbLXoXH7rc5c5VGZk2/ffvIc5dqAK+wlm0zDHNSLbnEtovacvjwwCpeNkL7a5Oh1KnXiZaFNpafR48M58FLGQTNmWCFaxkFX91vdEYrG6e4D6c5Kd9Qgig7+ZomR+FffgERXgg8QmollthbMKmUfHIOINkcq0prSkWRZ3tVrmjG/xjTVdJVgwtoU0+KPwC9m2Rlg==",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "FHu4Omz15UNGsEI_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([yEOlFUYnksfRcr_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FHu4Omz15UNGsEI_1(id));
        features.F2yLnzyxWZ3YNCS_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wXGawCGeKenFOp_query;
                    wXGawCGeKenFOp_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Plane 1" }
                    cPlane(context, id + "F2yLnzyxWZ3YNCS_1", { "entities" : qUnion([wXGawCGeKenFOp_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F2yLnzyxWZ3YNCS_1(id));
        features.FL7nXmyyogajjaZ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFL7nXmyyogajjaZ_1 = { "gRJj9xeQFDZg" : [0.0, -0.014139652252197266, 0.0, -1.0, -0.04663965225219727, 0.018360347747802735] };
                    {
                    }
                    var mkBHHPfVaCujxl_query;
                    mkBHHPfVaCujxl_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$F2yLnzyxWZ3YNCS_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "FL7nXmyyogajjaZ_1", { "sketchPlane" : qUnion([mkBHHPfVaCujxl_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "gRJj9xeQFDZg", { "construction" : false, "index" : "0" });
                    {
                        var yYBrrKMTkJWAQY_query;
                        yYBrrKMTkJWAQY_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "gRJj9xeQFDZg.startSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "gRJj9xeQFDZg.start", "externalSecond" : qUnion([yYBrrKMTkJWAQY_query]) });
                    }
                    {
                        skConstraint(sketch, "gRJj9xeQFDZg.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "gRJj9xeQFDZg" });
                    }
                    {
                        var LVWmGEmgUZWFME_query;
                        LVWmGEmgUZWFME_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "Qs7fqZkfYUhT", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "externalEntity1" : qUnion([LVWmGEmgUZWFME_query]), "localEntity2" : "gRJj9xeQFDZg" });
                    }
                    {
                        skConstraint(sketch, "kPy3H3KmKFtI", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "gRJj9xeQFDZg", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(65 * millimeter), 'expression' : "65 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4799618333305277, "labelDistance" : -0.02873753197491169 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFL7nXmyyogajjaZ_1);
                    skSolve(sketch);
                }
            };
        try(features.FL7nXmyyogajjaZ_1(id));
        features.FREjxJkH0g1x2VZ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                        features.F6QkHqS8ZHGDs6H = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var VMfZxGYntZxlpy_query;
                                    VMfZxGYntZxlpy_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FL7nXmyyogajjaZ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$gRJj9xeQFDZgstart",id);
                                    annotation { "Feature Name" : "Mate connector" }
                                    mateConnector(context, id + "F6QkHqS8ZHGDs6H", { "originType" : OriginCreationType.ON_ENTITY, "originQuery" : qUnion([VMfZxGYntZxlpy_query]), "entityInferenceType" : EntityInferenceType.POINT, "secondaryOriginQuery" : qUnion([]), "originAdditionalQuery" : qUnion([]), "realign" : false, "primaryAxisQuery" : qUnion([]), "secondaryAxisQuery" : qUnion([]), "transform" : true, "translationX" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationY" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationZ" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "rotationType" : RotationType.ABOUT_Z, "rotation" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "allowOwnerEntity" : false, "requireOwnerPart" : false, "ownerPart" : qUnion([]), "specifyNormal" : false, "nx" : { 'value' : try(0), 'expression' : "0" }.value, "ny" : { 'value' : try(0), 'expression' : "0" }.value, "nz" : { 'value' : try(0), 'expression' : "0" }.value, "flipPrimary" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "isForSubFeature" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.F6QkHqS8ZHGDs6H(id));
                    }
                    var WTogntyyGLcONh_query;
                    WTogntyyGLcONh_query = qUnion([ qEverything(EntityType.BODY)]);
                    var NfGUliiOPqldyk_query;
                    NfGUliiOPqldyk_query = qBodyType(qCreatedBy(id + "F6QkHqS8ZHGDs6H", EntityType.BODY), BodyType.MATE_CONNECTOR);
                    annotation { "Feature Name" : "Derived 1" }
                    importDerived(context, id + "FREjxJkH0g1x2VZ_1", { "newUI" : true, "partStudio" : { "buildFunction" : ead4cde4e81e182a5d95ff6b1::m5d5795101bf37b2683c812dd::build, "configuration" : {}, "partQuery" : qUnion([WTogntyyGLcONh_query]) } as PartStudioData, "location" : qUnion([NfGUliiOPqldyk_query]), "placement" : DerivedPlacementType.AT_ORIGIN, "mateConnectorIndex" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "mateConnectorId" : { 'value' : try(0), 'expression' : "0" }.value, "mateConnectorIndexInFeature" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "includeMateConnectors" : true, "parts" : qUnion([]), "buildFunction" : function()
                                {
                                }, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FREjxJkH0g1x2VZ_1(id));
        features.FsSOtGfYacmGnk1_5 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFsSOtGfYacmGnk1_5 = { "sRPtNGRYQPTO.bottom" : [-5.886331686692581E-19, 0.02700000000000001, 1.0, 1.1564823173178715E-16, -0.01800000000000001, -0.009000000000000001], "sRPtNGRYQPTO.top" : [5.886331686692585E-19, -0.02700000000000001, 1.0, 1.1564823173178715E-16, -0.01799999999999999, -0.009000000000000001], "sRPtNGRYQPTO.left" : [-0.018000000000000002, -4.968691320166162E-19, 2.1684043449710089E-16, -1.0, -0.027000000000000003, 0.027000000000000014], "sRPtNGRYQPTO.right" : [0.018000000000000002, -3.7629016701063536E-18, 2.1684043449710089E-16, -1.0, -0.027000000000000017, 0.027], "sRPtNGRYQPTO.middle" : [0.0, 0.0], "m80T3TkVASy8" : [0.0, 0.0325, 1.0, 0.0, 0.00675, -1.0, 0.3277989257841258, 2.8137937278056673], "6JKlJ8wocMmC.0.trimOffspring" : [5.886331686692585E-19, -0.02700000000000001, 1.0, 1.1564823173178715E-16, 0.009000000000000001, 0.01800000000000001], "bcaCwW32zU0F" : [1.9265764003564083E-4, -0.02700000000000001, 1.0, 1.6081226496766366E-16, -0.009192657640035642, 0.00880734235996436], "n1yftFNQz1dz" : [0.0, -0.02700000000000001], "n1yqwzY3ENYn" : [-0.009293588160283141, 0.02613667656435903, -0.32195993571697096, -0.9467532940492597, -0.009016660470458706, -9.118779317350467E-4], "EDbOEkzy2Cl3" : [0.006459253386524658, 0.03447130297530833, 0.321959935716971, -0.9467532940492597, -2.1328321966284118E-4, 0.00789149931906082], "4Oy7g0QrCSCv.0.trimOffspring" : [-5.886331686692581E-19, 0.02700000000000001, 1.0, 1.1564823173178715E-16, 0.009000000000000001, 0.01799999999999999], "pXIecqSz2tu7" : [3.5451445728540475E-4, 0.02700000000000001, -1.0, -2.381129116465225E-16, -0.008645485542714597, 0.009354514457285405], "N7Xkco3GsR6U" : [0.0, 0.02700000000000001], "a3XZo2aQwRE9" : [0.0, 0.0325, 1.0, 0.0, 0.004, -1.0], "3Zwn3OQaqvq3" : [0.32779892578412584], "lY4xPHJPf2Q7" : [2.8137937278056673] };
                    {
                    }
                    var mZYxyBcnedVhCN_query;
                    mZYxyBcnedVhCN_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FsSOtGfYacmGnk1_5", { "sketchPlane" : qUnion([mZYxyBcnedVhCN_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "sRPtNGRYQPTO.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "sRPtNGRYQPTO.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "sRPtNGRYQPTO.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "sRPtNGRYQPTO.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "sRPtNGRYQPTO.middle", { "construction" : true, "index" : "0" });
                    skArc(sketch, "m80T3TkVASy8", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "6JKlJ8wocMmC.0.trimOffspring", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "bcaCwW32zU0F", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "n1yftFNQz1dz", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "n1yqwzY3ENYn", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "EDbOEkzy2Cl3", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "4Oy7g0QrCSCv.0.trimOffspring", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "pXIecqSz2tu7", { "construction" : true, "index" : "0" });
                    skPoint(sketch, "N7Xkco3GsR6U", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "a3XZo2aQwRE9", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "sRPtNGRYQPTO.middle", "localEntity1" : "sRPtNGRYQPTO.top.start", "localEntity2" : "4Oy7g0QrCSCv.0.trimOffspring.end" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "sRPtNGRYQPTO.middle", "localEntity1" : "6JKlJ8wocMmC.0.trimOffspring.end", "localEntity2" : "sRPtNGRYQPTO.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.top", "localSecond" : "sRPtNGRYQPTO.left" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.bottom", "localSecond" : "sRPtNGRYQPTO.top" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.left", "localSecond" : "sRPtNGRYQPTO.right" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.top" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.bottom.start", "localSecond" : "sRPtNGRYQPTO.left.start" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4Oy7g0QrCSCv.0.trimOffspring.end", "localSecond" : "sRPtNGRYQPTO.right.start" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.top.start", "localSecond" : "sRPtNGRYQPTO.left.end" });
                    }
                    {
                        skConstraint(sketch, "sRPtNGRYQPTO.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "6JKlJ8wocMmC.0.trimOffspring.end", "localSecond" : "sRPtNGRYQPTO.right.end" });
                    }
                    {
                        var jbpHzfxcqcWsLJ_query;
                        jbpHzfxcqcWsLJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "sRPtNGRYQPTO.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.middle", "externalSecond" : qUnion([jbpHzfxcqcWsLJ_query]) });
                    }
                    {
                        var qvmHknpAmpSvrX_query;
                        qvmHknpAmpSvrX_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1AQD1GCJqxBk1wWk9MgFRD1dAQxvr3BZ3ppTMe39t9+3b3ZR7AtpPmtg6560GlWnEu1KETVulLLKxA7tr7j2S3RnJ3DCkjC0LRWx7jDaYxptGez0AbdVAXcWqRHznrgAuQF6vsbbiaC8B/A/cBxwvMCziq1mrzWE4hYhhlJKU9oBtp7i9JNfeAVMjlrjsKIVGLhnqbLXoXH7rc5c5VGZk2/ffvIc5dqAK+wlm0zDHNSLbnEtovacvjwwCpeNkL7a5Oh1KnXiZaFNpafR48M58FLGQTNmWCFaxkFX91vdEYrG6e4D6c5Kd9Qgig7+ZomR+FffgERXgg8QmollthbMamUfHIOINkcq0prSkWRZ3tVrmjG/xjTVdJVgwtoU0+KPwC+UWRpA==",id);
                        var WRqnluhYrgMQIG_query;
                        WRqnluhYrgMQIG_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$Uw0uAO0jHFoarightR4R5R6R7S7$isStartTR8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "kLup1Cz1BNyg", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(qvmHknpAmpSvrX_query, WRqnluhYrgMQIG_query)]), "localSecond" : "sRPtNGRYQPTO.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 16.780593529280093, "labelDistance" : 0.01985241658985614 * meter });
                    }
                    {
                        var OszMsRoKzwqXlx_query;
                        OszMsRoKzwqXlx_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1AQD1GCJqxBk1wWk9MgFRD1dAQxvr3BZ3ppTMe39t9+3b3ZR7AtpPmtg6560GlWnEu1KETVulLLKxA7tr7j2S3RnJ3DCkjC0LRWx7jDaYxptGez0AbdVAXcWqRHznrgAuQF6vsbbiaC8B/A/cBxwvMCziq1mrzWE4hYhhlJKU9oBtp7i9JNfeAVMjlrjsKIVGLhnqbLXoXH7rc5c5VGZk2/ffvIc5dqAK+wlm0zDHNSLbnEtovacvjwwCpeNkL7a5Oh1KnXiZaFNpafR48M58FLGQTNmWCFaxkFX91vdEYrG6e4D6c5Kd9Qgig7+ZomR+FffgERXgg8QmollthbMamUfHIOINkcq0prSkWRZ3tVrmjG/xjTVdJVgwtoU0+KPwC+UWRpA==",id);
                        var VGnaWAvZxNSEtV_query;
                        VGnaWAvZxNSEtV_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomR4R5R6R7S7$isStartTR8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "p1qn2UnnNlwI", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(OszMsRoKzwqXlx_query, VGnaWAvZxNSEtV_query)]), "localSecond" : "sRPtNGRYQPTO.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.22422754487580812, "labelDistance" : 0.025430822744965546 * meter });
                    }
                    {
                        var sRXuShIlqyXkno_query;
                        sRXuShIlqyXkno_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "m80T3TkVASy8.centerSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "m80T3TkVASy8.center", "externalSecond" : qUnion([sRXuShIlqyXkno_query]) });
                    }
                    {
                        var SzjSzPwsSUDanH_query;
                        SzjSzPwsSUDanH_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FL7nXmyyogajjaZ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$gRJj9xeQFDZgstart",id);
                        skConstraint(sketch, "UQafS1cfLP7x", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([SzjSzPwsSUDanH_query]), "localSecond" : "m80T3TkVASy8.center" });
                    }
                    {
                        skConstraint(sketch, "uynQ38i1TeBc.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "bcaCwW32zU0F.end", "localSecond" : "sRPtNGRYQPTO.top" });
                    }
                    {
                        skConstraint(sketch, "6JKlJ8wocMmC.0.coincCurves", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.top", "localSecond" : "6JKlJ8wocMmC.0.trimOffspring", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "2AMpfsf3dDAT.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "bcaCwW32zU0F.end", "localSecond" : "6JKlJ8wocMmC.0.trimOffspring.start", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "bcaCwW32zU0F.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "bcaCwW32zU0F.start", "localSecond" : "sRPtNGRYQPTO.top.end" });
                    }
                    {
                        skConstraint(sketch, "n1yftFNQz1dz.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "n1yftFNQz1dz", "localEntity2" : "bcaCwW32zU0F" });
                    }
                    {
                        var iYziJutsPOPihj_query;
                        iYziJutsPOPihj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "XtHHCGr4QJLn", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([iYziJutsPOPihj_query]), "localSecond" : "n1yftFNQz1dz" });
                    }
                    {
                        skConstraint(sketch, "7yP3aXKqRx8s", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "bcaCwW32zU0F", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(18 * millimeter), 'expression' : "18 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.14612426454816435, "labelDistance" : 0.018587046891450874 * meter });
                    }
                    {
                        skConstraint(sketch, "4Oy7g0QrCSCv.0.coincCurves", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "sRPtNGRYQPTO.bottom", "localSecond" : "4Oy7g0QrCSCv.0.trimOffspring", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "4Oy7g0QrCSCv.0.coinc2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4Oy7g0QrCSCv.0.trimOffspring.start", "localSecond" : "EDbOEkzy2Cl3.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "4voB23KPZMpY.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "n1yqwzY3ENYn.start", "localSecond" : "m80T3TkVASy8.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "FFITcuiEnA4q.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "n1yqwzY3ENYn.end", "localSecond" : "sRPtNGRYQPTO.bottom.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "oF6lUVTJH21B.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "EDbOEkzy2Cl3.start", "localSecond" : "m80T3TkVASy8.start", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "pXIecqSz2tu7.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "pXIecqSz2tu7.start", "localSecond" : "EDbOEkzy2Cl3.end" });
                    }
                    {
                        skConstraint(sketch, "pXIecqSz2tu7.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "pXIecqSz2tu7.end", "localSecond" : "sRPtNGRYQPTO.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "N7Xkco3GsR6U.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "N7Xkco3GsR6U", "localEntity2" : "pXIecqSz2tu7" });
                    }
                    {
                        var MZbBWpsEntXxaq_query;
                        MZbBWpsEntXxaq_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "hPXydIPTjYJZ", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([MZbBWpsEntXxaq_query]), "localSecond" : "N7Xkco3GsR6U" });
                    }
                    {
                        skConstraint(sketch, "3Zwn3OQaqvq3", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "m80T3TkVASy8", "localSecond" : "EDbOEkzy2Cl3" });
                    }
                    {
                        skConstraint(sketch, "lY4xPHJPf2Q7", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "n1yqwzY3ENYn", "localSecond" : "m80T3TkVASy8" });
                    }
                    {
                        skConstraint(sketch, "48KEfihWy9v4", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "pXIecqSz2tu7", "localSecond" : "bcaCwW32zU0F" });
                    }
                    {
                        skConstraint(sketch, "a3XZo2aQwRE9.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "a3XZo2aQwRE9.center", "localSecond" : "m80T3TkVASy8.center" });
                    }
                    {
                        skConstraint(sketch, "p79enQtd9ELK", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "a3XZo2aQwRE9", "length" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "labelRatio" : 3.2606385640828615, "labelAngle" : 1.1358617276743666 * radian });
                    }
                    {
                        skConstraint(sketch, "f7qfM6fWAdHz", { "constraintType" : ConstraintType.RADIUS, "index" : "0", "name" : "", "localFirst" : "m80T3TkVASy8", "length" : { 'value' : try(6.75 * millimeter), 'expression' : "6.75 mm" }.value, "labelRatio" : 1.832205366317018, "labelAngle" : 2.480485828391659 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFsSOtGfYacmGnk1_5);
                    skSolve(sketch);
                }
            };
        try(features.FsSOtGfYacmGnk1_5(id));
        features.FoGaYoAaUWFockk_5 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var MwuEJlKgZyFCWn_query;
                    MwuEJlKgZyFCWn_query = qSketchRegion(id + "FsSOtGfYacmGnk1_5", true);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FoGaYoAaUWFockk_5", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([MwuEJlKgZyFCWn_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FoGaYoAaUWFockk_5(id));
        features.F9DQihhx4nT7OoP_6 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qLrkfGBACjUceP_query;
                    qLrkfGBACjUceP_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_EDGE",id);
                    var CpInenEXpNGQam_query;
                    CpInenEXpNGQam_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomC0M5R4R5R6R7R8RaRbRcRdSc$n1yqwzY3ENYnR4R5R6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_EDGE",id);
                    var AwrjQqgTdBsahN_query;
                    AwrjQqgTdBsahN_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightC0M5R4R5R6R7R8RaRbRcRdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_EDGE",id);
                    var hqXYpQWbrdUKsR_query;
                    hqXYpQWbrdUKsR_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$EDbOEkzy2Cl3C0M5R4R5R6R7R8RaRbRcRdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_EDGE",id);
                    var jGepPclmDyyhHL_query;
                    jGepPclmDyyhHL_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightC0M5R4R5R6R7R8RaRbRcRdSc.1.d$6JKlJ8wocMmC0trimOffspringR4R5R6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_EDGE",id);
                    var dnXezcMKzhkDAl_query;
                    dnXezcMKzhkDAl_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$sRPtNGRYQPTOtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "F9DQihhx4nT7OoP_6", { "filletType" : FilletType.EDGE, "entities" : qUnion([qLrkfGBACjUceP_query, CpInenEXpNGQam_query, AwrjQqgTdBsahN_query, hqXYpQWbrdUKsR_query, jGepPclmDyyhHL_query, dnXezcMKzhkDAl_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.F9DQihhx4nT7OoP_6(id));
        features.FkqP8oenxIdVFWj_6 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                        features.FGe4zOfJSiVoBJi = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var FaBfdbOMcnvTyE_query;
                                    FaBfdbOMcnvTyE_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FL7nXmyyogajjaZ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$gRJj9xeQFDZgstart",id);
                                    annotation { "Feature Name" : "Mate connector" }
                                    mateConnector(context, id + "FGe4zOfJSiVoBJi", { "originType" : OriginCreationType.ON_ENTITY, "originQuery" : qUnion([FaBfdbOMcnvTyE_query]), "entityInferenceType" : EntityInferenceType.POINT, "secondaryOriginQuery" : qUnion([]), "originAdditionalQuery" : qUnion([]), "realign" : false, "primaryAxisQuery" : qUnion([]), "secondaryAxisQuery" : qUnion([]), "transform" : true, "translationX" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationY" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationZ" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "rotationType" : RotationType.ABOUT_Z, "rotation" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "allowOwnerEntity" : false, "requireOwnerPart" : false, "ownerPart" : qUnion([]), "specifyNormal" : false, "nx" : { 'value' : try(0), 'expression' : "0" }.value, "ny" : { 'value' : try(0), 'expression' : "0" }.value, "nz" : { 'value' : try(0), 'expression' : "0" }.value, "flipPrimary" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "isForSubFeature" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.FGe4zOfJSiVoBJi(id));
                    }
                    var QAGXTQAVmVBBMA_query;
                    QAGXTQAVmVBBMA_query = qUnion([ qEverything(EntityType.BODY)]);
                    var BxzAzSioEYYIjW_query;
                    BxzAzSioEYYIjW_query = qBodyType(qCreatedBy(id + "FGe4zOfJSiVoBJi", EntityType.BODY), BodyType.MATE_CONNECTOR);
                    annotation { "Feature Name" : "Derived 2" }
                    importDerived(context, id + "FkqP8oenxIdVFWj_6", { "newUI" : true, "partStudio" : { "buildFunction" : e634b9ccfe20b56750d9a5f05::m5746d98e6f0de7d86f783d80::build, "configuration" : {}, "partQuery" : qUnion([QAGXTQAVmVBBMA_query]) } as PartStudioData, "location" : qUnion([BxzAzSioEYYIjW_query]), "placement" : DerivedPlacementType.AT_ORIGIN, "mateConnectorIndex" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "mateConnectorId" : { 'value' : try(0), 'expression' : "0" }.value, "mateConnectorIndexInFeature" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "includeMateConnectors" : true, "parts" : qUnion([]), "buildFunction" : function()
                                {
                                }, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FkqP8oenxIdVFWj_6(id));
        features.FwhM9361xHINbah_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WriuHKDhSEGGUB_query;
                    WriuHKDhSEGGUB_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMgLy6MXmZjgBckNkBePbAmipl6QRYjz6ytIJiHT6Yu2Kx2d79wfngPWJy6HeEpKwLgUL5yFsq39cTzBY9fUs4PHl5FQwBsl1JAPHfcoQJ8bYgMULJAWeBK9auX74Qz4GLl5lCa60HZcUiXaJmKeCSLmQgKhMTWg4Rh6MQHh8zGbtbx5jdhDuPldTD68/Ky5PPAwna+WJ1FCvhkeH4difBaSpx2Zg+PF/PU/Bsg9yv27AiV5lO8IB/0zV9XTu8+IkQo4PfNWQyWc+/gFQ2xiC9vY8WfazWhujKgxKo1RZYyYMQWi7qRoFJ6RKYjiDEdJ/pXF12M8xTM8x1SrW4s7N7Gt/Lgu5c0Fri/sCTQBEz2tS3E4XYMIqKIujM1/K1caaIEUR4socVdFgDKUBCjxdxq4leIgGvqnd01cYWhi6Fu6AV4a7P6Do/Odg/A8sZp0W222590aLYpx26FXJU9M29OdJRuU5cVVBDoXW7r3UJPaGgRWN8J7Yw/CBbff0v2SiIfWW4qaKu63TcMr3fu003oOCH7FsZaaXDjQNkf4O8enqo5NNL2iTcUTWmtsAG8ISm287TKqFJeN1rWBn2a7v95a2AQ=",id);
                    var sOBVwYFytwmzcr_query;
                    sOBVwYFytwmzcr_query=qCompressed(1.0,"&21a$eJx9UUtzgjAQ/jPbYx2DgHrkESnTCprgKL0wASKmKqEhVumvL+pMLx173P0e++3uk2vB8sRVN7coMqAULTvmojoxLWTtM80cNDf+IknXcIpGEJMwCCPnLfPxAkc+jryUTkEqUYmaHVrH9oa9MQNea6G7q8plgH8LagL2A0xz2IlWS3VvTsAj2EnCOOoB2XB1GxmWrgFh6SCK0MCGWUtjHWxTVhyDeo8y6ywUj5t++ud1nZtRCfQVJ95LhqMkTFLKod1zXezuAcKSFr1RSxY6Cki6XCRxLrWWx2tmYhKL2GRMJoSRnBSkpM/IGIxAy+Yf3IQD3+oHhGKABiWYcTeuhkvlUe9rqJU4xttt2yhRV49kwEabd2mw5Zng6UPSePUtV/Xm8uFyRUzP7m/rxn5653n5/W5TmMmApdJhq/VMFvt9ZskGX7Q6lZzk/aPoGi+S7Cr8AayDrlQ=",id);
                    annotation { "Feature Name" : "Boolean 1" }
                    booleanBodies(context, id + "FwhM9361xHINbah_7", { "operationType" : BooleanOperationType.UNION, "tools" : qUnion([WriuHKDhSEGGUB_query, sOBVwYFytwmzcr_query]), "targets" : qUnion([]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FwhM9361xHINbah_7(id));
        features.FQiyvkcFTy35uPx_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFQiyvkcFTy35uPx_7 = { "arABrKW9AWz6.0" : [0.013999999999999997, 0.02300000000000001, 0.0, 1.0, 0.0045000000000000005, 1.0, -3.8549410577262376E-16, 1.5707963267948966], "arABrKW9AWz6.1" : [0.018500000000000003, 3.2124508814385305E-19, 2.5699607051508244E-16, -1.0, -0.02300000000000001, 0.023], "arABrKW9AWz6.2" : [0.014000000000000007, -0.023, 1.0, 0.0, 0.0045000000000000005, 1.0, 0.0, 1.5707963267948963], "arABrKW9AWz6.3" : [-0.013, -0.02750000000000001, -1.0, -4.3368086899420197E-16, -0.02700000000000001, 9.999999999999957E-4], "arABrKW9AWz6.4" : [-0.013999999999999997, -0.02300000000000001, 0.0, -1.0, 0.0045000000000000005, 1.0, -3.8549410577262376E-16, 1.5707963267948966], "arABrKW9AWz6.5" : [-0.018500000000000003, -3.790692040097467E-18, -2.5699607051508244E-16, 1.0, -0.023000000000000007, 0.023000000000000013], "arABrKW9AWz6.6" : [-0.014000000000000007, 0.02300000000000001, -1.0, 0.0, 0.0045000000000000005, 1.0, 0.0, 1.5707963267948963], "arABrKW9AWz6.7" : [-0.013000000000000001, 0.02750000000000001, 1.0, 4.3368086899420177E-16, -0.0010000000000000078, 0.0011353041239157285], "arABrKW9AWz6.8" : [-0.011864695876084274, 0.03100000000000001, 0.0, -1.0, 0.0034999999999999996, -1.0, 4.956352788505163E-16, 1.242997401010771], "arABrKW9AWz6.9" : [-0.008118119189463266, 0.03114624123763025, 0.32195993571697096, 0.9467532940492597, -0.0013447019626354724, 0.0038953847000039146], "arABrKW9AWz6.10" : [0.0, 0.0325, -0.9322384037859867, 0.36184466074070487, 0.007250000000000005, 1.0, -0.04244695320905281, 2.4435478488124884], "arABrKW9AWz6.11" : [0.01053304958178424, 0.024044912624372482, 0.3219599357169711, -0.9467532940492596, -0.01139610179060459, -0.006156015127965201], "arABrKW9AWz6.12" : [0.011864695876084273, 0.03100000000000001, -0.9322384037859865, -0.36184466074070526, 0.0034999999999999996, -1.0, -0.042446953209053465, 1.200550447801718], "arABrKW9AWz6.13" : [0.013, 0.02750000000000001, 1.0, 4.3368086899420197E-16, -0.001135304123915725, 9.999999999999957E-4], "arABrKW9AWz6.12.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.10.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.8.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.11.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.7.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.6.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.1.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.0.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.9.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.2.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.4.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.3.offset" : [0.0, 0.0, 0.0, 0.0], "arABrKW9AWz6.5.offset" : [0.0, 0.0, 0.0, 0.0], "wfVydWp4kiED" : [2.4435478488124898], "iccPkc1SUvtr" : [-0.04244695320905298] };
                    {
                    }
                    var QEsGmNLkLBWycn_query;
                    QEsGmNLkLBWycn_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FQiyvkcFTy35uPx_7", { "sketchPlane" : qUnion([QEsGmNLkLBWycn_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skArc(sketch, "arABrKW9AWz6.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.1", { "construction" : false, "index" : "0" });
                    skArc(sketch, "arABrKW9AWz6.2", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.3", { "construction" : false, "index" : "0" });
                    skArc(sketch, "arABrKW9AWz6.4", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.5", { "construction" : false, "index" : "0" });
                    skArc(sketch, "arABrKW9AWz6.6", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.7", { "construction" : false, "index" : "0" });
                    skArc(sketch, "arABrKW9AWz6.8", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.9", { "construction" : false, "index" : "0" });
                    skArc(sketch, "arABrKW9AWz6.10", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.11", { "construction" : false, "index" : "0" });
                    skArc(sketch, "arABrKW9AWz6.12", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "arABrKW9AWz6.13", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.13.start", "localSecond" : "arABrKW9AWz6.12.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.12.start", "localSecond" : "arABrKW9AWz6.11.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.11.start", "localSecond" : "arABrKW9AWz6.10.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.9.start", "localSecond" : "arABrKW9AWz6.8.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi4", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.3.start", "localSecond" : "arABrKW9AWz6.2.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi5", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.2.start", "localSecond" : "arABrKW9AWz6.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi6", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.10.start", "localSecond" : "arABrKW9AWz6.9.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi7", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.13.end", "localSecond" : "arABrKW9AWz6.0.start", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi8", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.5.start", "localSecond" : "arABrKW9AWz6.4.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi9", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.1.start", "localSecond" : "arABrKW9AWz6.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi10", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.4.start", "localSecond" : "arABrKW9AWz6.3.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi11", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.6.start", "localSecond" : "arABrKW9AWz6.5.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi12", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.7.start", "localSecond" : "arABrKW9AWz6.6.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "arABrKW9AWz6.coi13", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.8.start", "localSecond" : "arABrKW9AWz6.7.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var XrzgTSPdnMXWIm_query;
                        XrzgTSPdnMXWIm_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var PUBTlqzoXpBgCZ_query;
                        PUBTlqzoXpBgCZ_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.distance", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(XrzgTSPdnMXWIm_query, PUBTlqzoXpBgCZ_query)]), "localSecond" : "arABrKW9AWz6.13", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5, "labelDistance" : 5.000000000000005E-5 * meter, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var PkjzPMnworTVwQ_query;
                        PkjzPMnworTVwQ_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var uCKVLvkKliGfMx_query;
                        uCKVLvkKliGfMx_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var OJSWkMSxNiRhUa_query;
                        OJSWkMSxNiRhUa_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var hqAlFiqfVcvEWn_query;
                        hqAlFiqfVcvEWn_query=qCompressed(1.0,"&2b7$eJx9UluTmjAU/jOnj3UMCugjYqBMV8ATOrv2hQkkakYkNMTu2l9fxJ3uw459zLl9t3xZubC9SHPdeKyCqpGtkCIy+hyQcLpxGXFAqJ6fK3W4cKt0u+aWB2TjfO4U104yMoMMkzhJg6dyTXOarmka7tgStFEH1fKmD5zxMAfZWmWvt60VB/rvweZA1zEd2BxVb7W5FxcQIg2KJEuHhu6kGSETsXIgEQFhhEw8iHqW2Xi/4/U5bk+kdF+VkVk3oP+6SRwPCWDfaRF+K2laJMWOSehP0tbHO4FEsHqArzJ6+nN1wmZ244oueujjApdYYY0CJasnZCJgnl39w3RrQhb+nlqjztl+33dGtYePlbC+s1tCpGO+0wH/8Rzp+nQqXd3RN2suQmI92MGeaV6U79Lfg0haq8cgPCQ309HBGc4D7yErD3rMbRrjbpsXWaWt1ecHw1+JmMzA6u4//Tk0cm+RTJE4jzCBz15+aodvX5Eu0Q39IcAoCOltjvmgema5scWwQvxB6BBkkJfjwCePFhAt11t1PL7N28LPdF56uotU00g7WrR6Gv7TaNFfeWzdew==",id);
                        skConstraint(sketch, "arABrKW9AWz6.12.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.12", "externalMaster" : qUnion([qCoEdge(PkjzPMnworTVwQ_query, uCKVLvkKliGfMx_query)]), "externalSecond" : qUnion([qCoEdge(OJSWkMSxNiRhUa_query, hqAlFiqfVcvEWn_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var IrRIfAvckYQizn_query;
                        IrRIfAvckYQizn_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var ZNxhUDhGGibLRN_query;
                        ZNxhUDhGGibLRN_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var BHQvAGFVsOCqQU_query;
                        BHQvAGFVsOCqQU_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var XYkPczpvhUhHUH_query;
                        XYkPczpvhUhHUH_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$m80T3TkVASy8R4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.10.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.10", "externalMaster" : qUnion([qCoEdge(IrRIfAvckYQizn_query, ZNxhUDhGGibLRN_query)]), "externalSecond" : qUnion([qCoEdge(BHQvAGFVsOCqQU_query, XYkPczpvhUhHUH_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var ndUxRSuGqhLAcW_query;
                        ndUxRSuGqhLAcW_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var aQoYpyyGNyyCCt_query;
                        aQoYpyyGNyyCCt_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var tUDRpUnhMTzexD_query;
                        tUDRpUnhMTzexD_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var TNkEYrOMrnkzHv_query;
                        TNkEYrOMrnkzHv_query=qCompressed(1.0,"&2d9$eJx9kk1zmzAQhv+MeqzHAgPmiEFQpjFgiU5CL4wA2dbwISLkOuTXV8aZ9pBxjqt9d/fdZ/VtZ4HDhcl5b5MKVB0bGtaEUvQe9Nd7i0ADNHyifcVPF6q4GAKqqAf3xudMPo+MQBOkOI7ixHsqA5ShJECJXxAXCMlPfKDd5BlLYwrYoLiab1U7CtC/gGwACiKk3Zz5pIS8P26Bj5GXx2miE2JkchkZNzsDxI0HCYQrG4QTSVV0LGjdR0MLS+vKJUtHPf31tuLSqAHkJ8r9HyVK8jgvCANTy1R9vhuIG1LrRhPOVBLh4pDlaSWUEv3NM7awjR28xS6ucI0bzEgNBji/Xt8LEyXF8F/g13dPLghFRAvh0V/PoajbtrTEiN6UvDQM1xoCeUZZXn4s/IE/HpRY8NsY3lBjA5t44+lo/cDGd2iuTKDE+EV+Azp2VA/3QEGVovZ9NvzOfCRawVUDNunsnNYH6RP/z1pJ3qfH4zRKPpwe9qbmy29h0MMVIxdbvqNPHHo+uumIA/hEFJUq1yXQ0VD0qb2sXASfeG5B6AYHfj6/bYbcSUVW2mIMedcxteDcPekft+D8C2/Z6BY=",id);
                        skConstraint(sketch, "arABrKW9AWz6.8.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.8", "externalMaster" : qUnion([qCoEdge(ndUxRSuGqhLAcW_query, aQoYpyyGNyyCCt_query)]), "externalSecond" : qUnion([qCoEdge(tUDRpUnhMTzexD_query, TNkEYrOMrnkzHv_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var wFsSFTLUxnlGeW_query;
                        wFsSFTLUxnlGeW_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var MVkkQLilpiPcLP_query;
                        MVkkQLilpiPcLP_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var ZzCXMSkDPfJrdp_query;
                        ZzCXMSkDPfJrdp_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var vRbZFmyFFAPohM_query;
                        vRbZFmyFFAPohM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$EDbOEkzy2Cl3R4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.11.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.11", "externalMaster" : qUnion([qCoEdge(wFsSFTLUxnlGeW_query, MVkkQLilpiPcLP_query)]), "externalSecond" : qUnion([qCoEdge(ZzCXMSkDPfJrdp_query, vRbZFmyFFAPohM_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var XwMnUIjEzgmdQn_query;
                        XwMnUIjEzgmdQn_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var bXlegXvhbiZLjE_query;
                        bXlegXvhbiZLjE_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var sZuWxRWXddQLMU_query;
                        sZuWxRWXddQLMU_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var ogCjWKvdCyttBY_query;
                        ogCjWKvdCyttBY_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.7.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.7", "externalMaster" : qUnion([qCoEdge(XwMnUIjEzgmdQn_query, bXlegXvhbiZLjE_query)]), "externalSecond" : qUnion([qCoEdge(sZuWxRWXddQLMU_query, ogCjWKvdCyttBY_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var JwIcAvAgfVUvtt_query;
                        JwIcAvAgfVUvtt_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var iIMSqQlIiTpSon_query;
                        iIMSqQlIiTpSon_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var KnxOduvXzVyJVb_query;
                        KnxOduvXzVyJVb_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var RrEvjnbrkElKiN_query;
                        RrEvjnbrkElKiN_query=qCompressed(1.0,"&2b7$eJx9kk1zmzAQhv+MeqzHAgP2EWNBmcaAV3QSemEEyLaGD1EhN3F/fWWcaQ4Z97jad3fffVZftg46XLi67l1aoarjQ8ObUMnex8Fy71BsoUZMrK/E6cK0kMOOaebjvfU5k19HTrGNUoijOPGfyh3JSLIjSVDQDZJKnMTAusm35sYM8UELfb1VbRki/wK6QmQXEePmLCYt1f1xjQIgfh6niUnIkat5ZNxsLRQ3PqYYL1wUTjTV0bFgdR8NLS6dV6F4Oprpv24rzo0aRL+TPPhWkiSP84JyNLVc1+e7gbihtWk0QaaTCIpDlqeV1Fr2N8/ggAserGEDFdTQAKdfsb1YoY4f9UcyqO9+NiiUESukz348h7Ju29KRI3nT6tJwqA0A+kyyvHxf9h19PGg5o3cB3zCDBTasfBMt/2PBRlqOgK0HktoQrVLS/rlaQWc/Ei3wokGr9OqdlgcV0OD3UivRp8fjNCoxnB72ZvbLT2mxwyuQDTiBZw4Y+gG56aiHxEQ1Uzo3Jdgza5tD+lk5Cz4RW6NwszuI8/ltNeReKrPSlWMouo7rGdj2yfynGdhfMWjdGQ==",id);
                        skConstraint(sketch, "arABrKW9AWz6.6.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.6", "externalMaster" : qUnion([qCoEdge(JwIcAvAgfVUvtt_query, iIMSqQlIiTpSon_query)]), "externalSecond" : qUnion([qCoEdge(KnxOduvXzVyJVb_query, RrEvjnbrkElKiN_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var LuprZaqtNWxrGx_query;
                        LuprZaqtNWxrGx_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var owpVqbgdYoGfaF_query;
                        owpVqbgdYoGfaF_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var zgUTgqxVjQOwHP_query;
                        zgUTgqxVjQOwHP_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var zWqytgZUGDpyrF_query;
                        zWqytgZUGDpyrF_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.1.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.1", "externalMaster" : qUnion([qCoEdge(LuprZaqtNWxrGx_query, owpVqbgdYoGfaF_query)]), "externalSecond" : qUnion([qCoEdge(zgUTgqxVjQOwHP_query, zWqytgZUGDpyrF_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var UJqQajeVdoqqMZ_query;
                        UJqQajeVdoqqMZ_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var mSBKMWGcUaeVFi_query;
                        mSBKMWGcUaeVFi_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var qncoosvARKpDqf_query;
                        qncoosvARKpDqf_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var ObUHhoCYsOPvAb_query;
                        ObUHhoCYsOPvAb_query=qCompressed(1.0,"&2d6$eJx9kkFzmzAQhf+MeqzHAgP2EWNBmcaAV3RS98IIkI0GjKiQmzi/vgJn2kPGOUr7dvX2e/qyddDhytVt79ISlR3va16HSl58HCz3DsUWqsXILqU4X5kWst8xzXy8tz5W8tvAKbZRCnEUJ/5TsSMZSXYkCY50g6QSZ9GzbvSteTBDvNdC36auLUPk34GuENlFxLhpxKilul+uUQDEz+M0MQU5cDU/GddbC8W1jynGCxeFI011dDqy6hL1LS6cF6F4OpjXf08rzoNqRL+TPPhWkCSP8yPlaGy5rpq7gbim1cJBI2Q6ieB4yPLU+G70ZBkccMGDNWyghApq4EaLFzVapTfvvDyogAZ/llqJS3o6jYMS/fl/S1DdTW5QKCN2lD778RzKqm0LRw7kVatrzaEyVOgzyfLincB7HnGv5ZyHC3hiDxbYsPLdB66+YtvAKKXW8vKJxEZaDp/UV6jjp4ebm5DKlLRvNyvobMDWQx2zf/6SFju8ANmAE3gm39APyKSjHhIj1Uzp3LRgzwAwOftZMQs+sFujcLM7iKZ5XfW5l8qscOUQiq7jeka3fTLfbUb3F8UZ5mc=",id);
                        skConstraint(sketch, "arABrKW9AWz6.0.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.0", "externalMaster" : qUnion([qCoEdge(UJqQajeVdoqqMZ_query, mSBKMWGcUaeVFi_query)]), "externalSecond" : qUnion([qCoEdge(qncoosvARKpDqf_query, ObUHhoCYsOPvAb_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var xOwGynvJnmAmFm_query;
                        xOwGynvJnmAmFm_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var FBiFRKfsAMSvhL_query;
                        FBiFRKfsAMSvhL_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var GKnfulyUlJIkax_query;
                        GKnfulyUlJIkax_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var GvCryYUcWtRuPq_query;
                        GvCryYUcWtRuPq_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$n1yqwzY3ENYnR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.9.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.9", "externalMaster" : qUnion([qCoEdge(xOwGynvJnmAmFm_query, FBiFRKfsAMSvhL_query)]), "externalSecond" : qUnion([qCoEdge(GKnfulyUlJIkax_query, GvCryYUcWtRuPq_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var ZlOowmgmPRucen_query;
                        ZlOowmgmPRucen_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var IhoRVIYgqwYNgD_query;
                        IhoRVIYgqwYNgD_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var jKYRKDRNkuoNwt_query;
                        jKYRKDRNkuoNwt_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var urNLWOzKArhXAJ_query;
                        urNLWOzKArhXAJ_query=qCompressed(1.0,"&300$eJx9ksFymzAQhl9GPcZjgQH7iIWgJDFgiU7iXBgBstEYEBVyHefpK+NMe8g4Bx2k/Xf317f7Y+2A7Ymry8alJShb3te8DpXsfIjmG4dCC9RiZF0pDiemhewDppkPN9bXSH4ZOIU2SEkcxYn/XAQ4w0mAE7SjKyCVOIietaNvTYUZ4L0W+nLNWjOA/13oAuAgwsZNI0Yt1e1xCRDBfh6niQnIgaupZVyvLRDXPqQQzlwQjjTV0X7Hqi7qj7BwzkLxdDDdf1+/OBWqAX3COfpZ4CSP8x3lYDxyXTU3A3FNq5kDRpLpJCK7bZanxnejr5aJQ1zikSVZkZJUpCbcaOGsBu7jU/u4PMtq06G5VqJL9/txUKI//E9B1c3kCoQyYjvps18voayOx8KRA37X6lRzUhkq9AVnefFJ4HMeca/lNA+XwCt7YhGbLHz3jqsHaBsYpdRadt9IbKDl8E18AVq+v/tzM6QyxcePi4Va+y6eB+iZswSL9OId5luFKPpztyKzX9+kxbZnglfEQZ7ZhNBH+KqjHhAj1Uzp3KRAz6AyG+FnxST4QnkJwlWwFU3zvuhzL5VZ4cohFG3L9QR5/WwWc4L8F4Ms8oo=",id);
                        skConstraint(sketch, "arABrKW9AWz6.2.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.2", "externalMaster" : qUnion([qCoEdge(ZlOowmgmPRucen_query, IhoRVIYgqwYNgD_query)]), "externalSecond" : qUnion([qCoEdge(jKYRKDRNkuoNwt_query, urNLWOzKArhXAJ_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var XMwwiswzzdrsAF_query;
                        XMwwiswzzdrsAF_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var uTNROFNhfGQacr_query;
                        uTNROFNhfGQacr_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var jzigOwPXNsljiL_query;
                        jzigOwPXNsljiL_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var WQiEvVLqTXCjUZ_query;
                        WQiEvVLqTXCjUZ_query=qCompressed(1.0,"&2b7$eJx9kk9zmzAQxb+MeqzHAgPmiLGgTGP+rOgk9MIIkG2NMaJCbkI/fQFnmkPGPUr7tPveb/VlZ6HsxtV4sGmFqpZ3DW8CJa8e9tcHi2IDNWJg10qcbkwL2e2ZZh4+GJ8r+dhzik2UQBRGsfdU7klK4j2J/YK6SCpxEh1rB89YGjPEOy30OL/aMUT+HegGkX1IJjdnMWip7pdb5APx8iiJp4LsuVpGRs3OQFHjYYrxykbBQBMdHgtWX8PugkvrVSie9NP0X3PEpVGD6HeS+99KEudRXlCOhgvX9fluIGpovTLRAKmOQyiyNE+07GfDYIENDmzBhQpqaIDTr9hcbVDLj/qj6Nd3My4KZMgK6bEfz4GsL5fSkj150+rWcKin9PSZpHn5nvSde9RpuXC3Ac+MwQATNp79n/k2qqTW8gp4Ddh4IKwnolVCLn9Gw2/NR6IVXjVok4zOaZ0pn/q/11qJa3I8Dr0S3elhb2a+/JQGy16BuGD5zrTAwPPJrKMOEgPVTOl8eoKdKfm0SC8tF8EnaFsUuPtMnM9vmy53EpmWtuwD0bZcL8x2T9N/Wpj9Bfvn3Rk=",id);
                        skConstraint(sketch, "arABrKW9AWz6.4.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.4", "externalMaster" : qUnion([qCoEdge(XMwwiswzzdrsAF_query, uTNROFNhfGQacr_query)]), "externalSecond" : qUnion([qCoEdge(jzigOwPXNsljiL_query, WQiEvVLqTXCjUZ_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var dGiUAHVRvcxjfy_query;
                        dGiUAHVRvcxjfy_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var kckHuZzGfiOqdV_query;
                        kckHuZzGfiOqdV_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var kcAsRVFSgNfwan_query;
                        kcAsRVFSgNfwan_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var gSfVpPKBCIhicO_query;
                        gSfVpPKBCIhicO_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$sRPtNGRYQPTOtopC0M5R4R5R6R7R8RaRbRcRdSc.1.d$6JKlJ8wocMmC0trimOffspringC0M5R4R5R6R7R8RaRbRcRdSc$bcaCwW32zU0FR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.3.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.3", "externalMaster" : qUnion([qCoEdge(dGiUAHVRvcxjfy_query, kckHuZzGfiOqdV_query)]), "externalSecond" : qUnion([qCoEdge(kcAsRVFSgNfwan_query, gSfVpPKBCIhicO_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var TvvgJrbDXkZWSg_query;
                        TvvgJrbDXkZWSg_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var pmBEPlyvUPfnaM_query;
                        pmBEPlyvUPfnaM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        var BcvgEtMUSpzHXS_query;
                        BcvgEtMUSpzHXS_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFI6yZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTeSoXEg==",id);
                        var TLijDuUfmEezhd_query;
                        TLijDuUfmEezhd_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$sRPtNGRYQPTOleftR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "arABrKW9AWz6.5.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "arABrKW9AWz6.13", "localSecondOffset" : "arABrKW9AWz6.5", "externalMaster" : qUnion([qCoEdge(TvvgJrbDXkZWSg_query, pmBEPlyvUPfnaM_query)]), "externalSecond" : qUnion([qCoEdge(BcvgEtMUSpzHXS_query, TLijDuUfmEezhd_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "wfVydWp4kiED", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.10", "localSecond" : "arABrKW9AWz6.11" });
                    }
                    {
                        skConstraint(sketch, "iccPkc1SUvtr", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "arABrKW9AWz6.10", "localSecond" : "arABrKW9AWz6.9" });
                    }
                    {
                        var GRmCkZBrjwCteC_query;
                        GRmCkZBrjwCteC_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FL7nXmyyogajjaZ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$gRJj9xeQFDZgstart",id);
                        skConstraint(sketch, "GgJEtp71OwAH", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([GRmCkZBrjwCteC_query]), "localSecond" : "arABrKW9AWz6.10.center" });
                    }
                    skSetInitialGuess(sketch, initialGuessFQiyvkcFTy35uPx_7);
                    skSolve(sketch);
                }
            };
        try(features.FQiyvkcFTy35uPx_7(id));
        features.F7vvvue4Q9o7PZ0_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var MLLXIiAPNzcSMa_query;
                    MLLXIiAPNzcSMa_query = qSketchRegion(id + "FQiyvkcFTy35uPx_7", true);
                    var CZFpcLKAQazYqv_query;
                    CZFpcLKAQazYqv_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMjGLI9eZOIEL0hugLx4ZEsQJbXsyALifx9BOgmdTl+0XenofOf+8F2wPnI1JDNSAcaVOHEWqbYJxskUjz3bzC4eX0ZCAZda6KEYOu5TgL42ZAJQuERG4Fn0ulWfh3MQYOQVcZaaQttxRbVoZcx8G8TMgwRCa2ZBy7XMYgqi17d83nL5HrPHaPNSTv94+dlwdeBRtljdH0UF+WZ4ehrK8VkonnVkAd4u5q//MUAeUBHclSgt4mJHOOhfua6fP33GjNTA7Zm/GmrhPiQnDLGNHTzBbjA3bkYLa0StUWWNamvErBkQTaeE1HhOZiBOchynxXcW34/xDM/xAlOj7izvvHTiFG/rSt1c4ObCnkAbMNHTphKH4zWIkGrqwcT+t3KlgQ7IcLyMU29VhihHaYjSYGeAWyUOQtLfvWfjGkMbw8AxDfCzcPcfHJPvAkTnqSOzbb3ZnndrtCzHbYfetToyY890lmxQXpRXEehebJneQ0M6MSCwvhHeW3sQ7e3H1cv9Pjoxn8FtQzUPWil5bXqfdUbPBeGvJDFS0wsH2hYI/83xpWpiE7LXVNY8pY3BBvCGoDLG2y6nWnMlje4EBFm++wDKbdfY",id);
                    annotation { "Feature Name" : "Extrude 5" }
                    extrude(context, id + "F7vvvue4Q9o7PZ0_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([MLLXIiAPNzcSMa_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([CZFpcLKAQazYqv_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F7vvvue4Q9o7PZ0_7(id));
        features.FQpHlTBC5FmBvkY_8 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var UOlaqCHUlXEmiF_query;
                    UOlaqCHUlXEmiF_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    var WaeuRhRYHuImyj_query;
                    WaeuRhRYHuImyj_query=qCompressed(1.0,"&276$eJx1kVlz2jAURv/M7Utn0FheWB6NLcChXiI5Sc2LR9gCVOoFWaTw7ytIJpNOJy/a7szR+e79Nvfg8SzUNZ6wLdRCyVdRL1TXBFY8ppaPze5R67YyDqLVUl/zay/mHMjHhblAwiUxgIMcdKfeHqcQUOLnUZqYQtcLxbXs2qie2xDVPmYYownCyEPmMIYFJb8uD8eVtccX+3lT4neX741Qe7F4jZIHb93v1enYXJel9UcqkfZsBqeb/P2/Gtia5MGqJEke5QUTMByFrg5vnlHNKvA2RZrtnIxToSimNnWoS71gamxGMzTiaLRFowqNajQB2fRKtppO2QSiOKNRkjNsQy0H3mzl/nxPE3LNfRzb/1fuStiBlEbLKPF/lCHJSBKSJCiMdafkXrb89+BjWlEcOKaF8zQsvhAyHZrBws3WB6updPL8NMFDaXU9uWh1roVx5MBeSJaXdwi2b07v03NNUDz7BN6hHSzGj8fViU03q2U4jFcN1yLo2lZUZnppb3gehE9xbFDOLQT5mRP6b4gPqmmrbAfN20okvDGZAX9KsDXiXZ9xrYVqDdeFIM2Kv5hqxVo=",id);
                    var mLyVZDtteTyxlC_query;
                    mLyVZDtteTyxlC_query=qCompressed(1.0,"&1ec$eJyFkMtuwjAQRX9muizCeZJlHoZalCTYkRDdRE5sgUVLUudR0q9vQqRuKtHlzJk7c+c+BTbsO6mHnc2QAUI1/KNQp463qrpGvOU+2hl/STbUkiETEko2JPZf8winOI5wHB6ZB5VWJ3Xl743vhMtxMQd5bVU7TKqAA/4tmAU42mBWwFk1baXn5gpCiv2MJPEIqlrq+0kiAgOI8BFDaOHAeq+G/lKus8G0u/SWu19Ky6Qer39O79wXCWBbnIUvOY4zkh2ZhOYi2/I8GyCClQsEXPuB3h48//DtLCe71KI2dahLV5TTgpZUsGdkjJPoITUeUAPQI/GI/1Gb1AqdMa0giY7zRFjMSXiwdvu+76S19yo3fVvmblXjW6s7IWkxRs8OOM3ySfgDQ3OY3g==",id);
                    annotation { "Feature Name" : "Boolean 2" }
                    booleanBodies(context, id + "FQpHlTBC5FmBvkY_8", { "operationType" : BooleanOperationType.UNION, "tools" : qUnion([UOlaqCHUlXEmiF_query, WaeuRhRYHuImyj_query, mLyVZDtteTyxlC_query]), "targets" : qUnion([]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FQpHlTBC5FmBvkY_8(id));
        features.FYu99PcrTO6fQAN_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFYu99PcrTO6fQAN_7 = { "TNB9J0fMJnLV.bottom" : [0.022422156296670433, 0.022120273143066926, -1.0, -1.2246467991473532E-16, -2.752309665083885E-4, 0.04511954355984926], "TNB9J0fMJnLV.top" : [0.022422156296670437, 0.015, -1.0, -1.2246467991473532E-16, -2.752309665083885E-4, 0.04511954355984926], "TNB9J0fMJnLV.left" : [0.022697387263178822, 0.021692159585654736, 3.0616169978683826E-16, -1.0, -4.281135574121901E-4, 0.006692159585654736], "TNB9J0fMJnLV.right" : [-0.02269738726317883, 0.021698252700283086, 3.0616169978683826E-16, -1.0, -4.2202044278383255E-4, 0.006698252700283092], "DXyOp5ACtgJP" : [0.0, 0.00779101485386491, 1.249000902703301E-16, -1.0, -0.007208985146135086, 0.00779101485386491] };
                    {
                    }
                    var gqQiAgzundKYjU_query;
                    gqQiAgzundKYjU_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "FYu99PcrTO6fQAN_7", { "sketchPlane" : qUnion([gqQiAgzundKYjU_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "TNB9J0fMJnLV.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "TNB9J0fMJnLV.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "TNB9J0fMJnLV.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "TNB9J0fMJnLV.right", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "DXyOp5ACtgJP", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.top", "localSecond" : "TNB9J0fMJnLV.left" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.bottom", "localSecond" : "TNB9J0fMJnLV.top" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.left", "localSecond" : "TNB9J0fMJnLV.right" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.top" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.bottom.start", "localSecond" : "TNB9J0fMJnLV.left.start" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.bottom.end", "localSecond" : "TNB9J0fMJnLV.right.start" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.top.start", "localSecond" : "TNB9J0fMJnLV.left.end" });
                    }
                    {
                        skConstraint(sketch, "TNB9J0fMJnLV.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.top.end", "localSecond" : "TNB9J0fMJnLV.right.end" });
                    }
                    {
                        skConstraint(sketch, "DXyOp5ACtgJP.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "DXyOp5ACtgJP.start", "localEntity2" : "TNB9J0fMJnLV.top" });
                    }
                    {
                        var XRYKTsIcYFiheD_query;
                        XRYKTsIcYFiheD_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "DXyOp5ACtgJP.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "DXyOp5ACtgJP.end", "externalSecond" : qUnion([XRYKTsIcYFiheD_query]) });
                    }
                    {
                        skConstraint(sketch, "1F4Bfgwc1jil", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "DXyOp5ACtgJP" });
                    }
                    {
                        skConstraint(sketch, "iP1Xijzwp6k7", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "TNB9J0fMJnLV.bottom", "direction" : DimensionDirection.MINIMUM, "length" : 45.39477452635765 * millimeter, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4096211620058868, "labelDistance" : 0.008692522451596879 * meter });
                    }
                    {
                        var LZDtuoaCPKBeon_query;
                        LZDtuoaCPKBeon_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "2p9b3HnKs5IJ", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([LZDtuoaCPKBeon_query]), "localSecond" : "TNB9J0fMJnLV.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(15 * millimeter), 'expression' : "15 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.36527805073077857, "labelDistance" : -0.021774576976895332 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFYu99PcrTO6fQAN_7);
                    skSolve(sketch);
                }
            };
        try(features.FYu99PcrTO6fQAN_7(id));
        features.FAVMOHFU3L963Aa_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var eJcvczccVtPGbN_query;
                    eJcvczccVtPGbN_query = qSketchRegion(id + "FYu99PcrTO6fQAN_7", true);
                    var YQfRdpsSHwcQTy_query;
                    YQfRdpsSHwcQTy_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    annotation { "Feature Name" : "Extrude 6" }
                    extrude(context, id + "FAVMOHFU3L963Aa_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([eJcvczccVtPGbN_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : true, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([YQfRdpsSHwcQTy_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FAVMOHFU3L963Aa_7(id));
        features.Ff30W4mxVYvnizc_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ZXppjHMNzEjiNx_query;
                    ZXppjHMNzEjiNx_query=qCompressed(1.0,"&3c9$eJx1UluXmjAY/DPpS8+RQ1RAHrkExS6gCbtd9oUTIGq8AA2h1f76RrR73F5eOB8MmczMN59cA6x7Ji6RQQpQMcG/syoQzckZe3pkYV09TYUUR1ZXdwReEQL1x99RtWXdgBjDGYNQwGrJ5SW9tMylAL2/kClA/hwp0h3vZCNuH2fAw8hJwyRWQNMyQSVv6rByxyCsHEgg1CwNaoamBhMEGO3Py8NC38Lz+OUth3cpn09MbFlAsj3XjXpZZBta8Bz+4IIlLbHBt6vV4b4KkC8o9RY5itMwzQgD3YHJcnfTGVakBAfahpd5uOjlTx1P8BQb2MSWR5WaUaGNSm1UaSOmjTaaBfipFbyWmBILhNEKh3FK4BhUvKOngm/7wY1PpTocjf9GBklwAhIczsPYecp9tEKxj2IvU6obwbe8pkcVMGa/laiLeEckFTL4hyiVkg2CpPd2onPOs9f9/njJYdOisxR9xZROFbizyq+bwHCKIcUTz1CrCRwP/cfojbPWUTlj697v3dn5eOX0dvS0YUJxUuA+Kdn5QAKnV69YH1oxvdO7iZ890G+0DQjM9WHxjczeFnO/MxcnKpnX1DUrVTeSVrEawH+OogxD4xoRek0R/hiRimQMh0xKwOtO0rpkMT2pRAF88FEp+U27olIyUSveKfCSVTZU9q4VqsnE0LoX+ePOlf2RKn2Q9ba9KkWamJu1E+cWprjAJSm1CUhj117qm2hZP73Ipn3X9cigDDsvUbIInidPtjlx6JVBJUe+olV6S+6Prk0sVX0bFE1zZLRuWvc2qFM2UD1DmCAv/QWpcytZ",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "Ff30W4mxVYvnizc_7", { "entities" : qUnion([ZXppjHMNzEjiNx_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Ff30W4mxVYvnizc_7(id));
        features.Fc8csPF6K0gs39q_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFc8csPF6K0gs39q_7 = { "xrtO1zHxTacT" : [-0.027000000000000003, 0.00145163934212178, 0.0, 1.0, -0.00145163934212178, 5.483606578782206E-4], "mWX5nnR2aJ4b" : [-0.028829277724027644, 0.002, -1.0, -1.2246467991473535E-16, -0.0018292777240276406, -3.2927772402764274E-4], "0q0aozRihB75" : [-0.0285, 0.0028642914472147823, 0.0, 1.0, -8.642914472147822E-4, 1.3570855278521865E-4], "vyzFMFKFQ9cZ" : [-0.026794963851467048, 0.003000000000000001, 1.0, 0.0, -0.0017050361485329533, 0.0012949638514670458], "xKjZKKiXoTeE" : [-0.025500000000000002, 0.002315930789336562, 6.123233995736766E-17, -1.0, -6.840692106634388E-4, 0.002315930789336562], "gnDgyiEJwzo6" : [-0.026655372232198715, 0.0, -1.0, 0.0, -0.0011553722321987134, 3.4462776780128795E-4] };
                    {
                        features.F58Xcqjuf9tQi2v = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var tyJVbipKXThfat_query;
                                    tyJVbipKXThfat_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$sRPtNGRYQPTOtopC0M5R4R5R6R7R8RaRbRcRdSc.1.d$6JKlJ8wocMmC0trimOffspringC0M5R4R5R6R7R8RaRbRcRdSc$bcaCwW32zU0FR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                                    annotation { "Feature Name" : "Edge point" }
                                    cPoint(context, id + "F58Xcqjuf9tQi2v", { "entities" : qUnion([tyJVbipKXThfat_query]), "parameter" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.F58Xcqjuf9tQi2v(id));
                    }
                    var EdOcJCudjQcmKM_query;
                    EdOcJCudjQcmKM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "Fc8csPF6K0gs39q_7", { "sketchPlane" : qUnion([EdOcJCudjQcmKM_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "xrtO1zHxTacT", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "mWX5nnR2aJ4b", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "0q0aozRihB75", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "vyzFMFKFQ9cZ", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "xKjZKKiXoTeE", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "gnDgyiEJwzo6", { "construction" : false, "index" : "0" });
                    {
                        var bcAgeYSMOLmcMu_query;
                        bcAgeYSMOLmcMu_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "xrtO1zHxTacT.startSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "xrtO1zHxTacT.start", "externalSecond" : qUnion([bcAgeYSMOLmcMu_query]) });
                    }
                    {
                        skConstraint(sketch, "xrtO1zHxTacT.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "xrtO1zHxTacT" });
                    }
                    {
                        skConstraint(sketch, "mWX5nnR2aJ4b.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "mWX5nnR2aJ4b.start", "localSecond" : "xrtO1zHxTacT.end" });
                    }
                    {
                        skConstraint(sketch, "mWX5nnR2aJ4b.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "mWX5nnR2aJ4b" });
                    }
                    {
                        skConstraint(sketch, "0q0aozRihB75.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "0q0aozRihB75.start", "localSecond" : "mWX5nnR2aJ4b.end" });
                    }
                    {
                        skConstraint(sketch, "0q0aozRihB75.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "0q0aozRihB75" });
                    }
                    {
                        skConstraint(sketch, "vyzFMFKFQ9cZ.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "vyzFMFKFQ9cZ.start", "localSecond" : "0q0aozRihB75.end" });
                    }
                    {
                        skConstraint(sketch, "vyzFMFKFQ9cZ.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "vyzFMFKFQ9cZ" });
                    }
                    {
                        skConstraint(sketch, "xKjZKKiXoTeE.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "xKjZKKiXoTeE.start", "localSecond" : "vyzFMFKFQ9cZ.end" });
                    }
                    {
                        skConstraint(sketch, "xKjZKKiXoTeE.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "xKjZKKiXoTeE", "localSecond" : "vyzFMFKFQ9cZ" });
                    }
                    {
                        var QuLESlRkPnFkUd_query;
                        QuLESlRkPnFkUd_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "xKjZKKiXoTeE.endSnap1", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "xKjZKKiXoTeE.end", "externalSecond" : qUnion([QuLESlRkPnFkUd_query]) });
                    }
                    {
                        skConstraint(sketch, "gnDgyiEJwzo6.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "gnDgyiEJwzo6.start", "localSecond" : "xKjZKKiXoTeE.end" });
                    }
                    {
                        skConstraint(sketch, "gnDgyiEJwzo6.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "gnDgyiEJwzo6.end", "localSecond" : "xrtO1zHxTacT.start" });
                    }
                    {
                        skConstraint(sketch, "C6ccWTK1qI5U", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "xrtO1zHxTacT", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5664635602090126, "labelDistance" : -0.0013755641430616278 * meter });
                    }
                    {
                        skConstraint(sketch, "pFzUT89Lbyva", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "vyzFMFKFQ9cZ", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.32721226724502916, "labelDistance" : -0.0015577907692641015 * meter });
                    }
                    {
                        skConstraint(sketch, "HWGoOv9UGE0w", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "gnDgyiEJwzo6", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.28121225714745784, "labelDistance" : -0.0014433526666834948 * meter });
                    }
                    {
                        var kQtRwlqRcbrFuT_query;
                        kQtRwlqRcbrFuT_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FL7nXmyyogajjaZ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$gRJj9xeQFDZg",id);
                        skConstraint(sketch, "LBR0FQFXbBp50", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "xrtO1zHxTacT.start", "externalSecond" : qUnion([kQtRwlqRcbrFuT_query]) });
                    }
                    {
                        var ebIvHNUBlqTfuJ_query;
                        ebIvHNUBlqTfuJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1Sf.7$F58Xcqjuf9tQi2vpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "aeAJSFuDgnS6", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([ebIvHNUBlqTfuJ_query]), "localSecond" : "xrtO1zHxTacT.start" });
                    }
                    {
                        skConstraint(sketch, "o7eNGvUoldjo", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "0q0aozRihB75", "direction" : DimensionDirection.MINIMUM, "length" : 1.0000000000000009 * millimeter, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.591288654876041, "labelDistance" : -5.909853045406657E-4 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFc8csPF6K0gs39q_7);
                    skSolve(sketch);
                }
            };
        try(features.Fc8csPF6K0gs39q_7(id));
        features.FbABS1tYstA2UCk_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var PrPDVirWmiTiSt_query;
                    PrPDVirWmiTiSt_query = qSketchRegion(id + "Fc8csPF6K0gs39q_7", true);
                    var RrFQcGLBwZLxcp_query;
                    RrFQcGLBwZLxcp_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMgLy6MXmZjgBckNkBePbAmipl6QRYjz6ytIJiHT6Yu2Kx2d79wfngPWJy6HeEpKwLgUL5yFsq39cTzBY9fUs4PHl5FQwBsl1JAPHfcoQJ8bYgMULJAWeBK9auX74Qz4GLl5lCa60HZcUiXaJmKeCSLmQgKhMTWg4Rh6MQHh8zGbtbx5jdhDuPldTD68/Ky5PPAwna+WJ1FCvhkeH4difBaSpx2Zg+PF/PU/Bsg9yv27AiV5lO8IB/0zV9XTu8+IkQo4PfNWQyWc+/gFQ2xiC9vY8WfazWhujKgxKo1RZYyYMQWi7qRoFJ6RKYjiDEdJ/pXF12M8xTM8x1SrW4s7N7Gt/Lgu5c0Fri/sCTQBEz2tS3E4XYMIqKIujM1/K1caaIEUR4socVdFgDKUBCjxdxq4leIgGvqnd01cYWhi6Fu6AV4a7P6Do/Odg/A8sZp0W222590aLYpx26FXJU9M29OdJRuU5cVVBDoXW7r3UJPaGgRWN8J7Yw/CBbff0v2SiIfWW4qaKu63TcMr3fu003oOCH7FsZaaXDjQNkf4O8enqo5NNL2iTcUTWmtsAG8ISm287TKqFJeN1rWBn2a7v95a2AQ=",id);
                    annotation { "Feature Name" : "Extrude 7" }
                    extrude(context, id + "FbABS1tYstA2UCk_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([PrPDVirWmiTiSt_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(30 * millimeter), 'expression' : "30 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : true, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([RrFQcGLBwZLxcp_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FbABS1tYstA2UCk_7(id));
        features.FcjI5UbvwSS3fvP_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vhgLwVXHNoExZp_query;
                    vhgLwVXHNoExZp_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc8csPF6K0gs39q_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$vyzFMFKFQ9cZC0M5R4R5R6R7R8RaRbRcRdSc$xKjZKKiXoTeER4R5R6R7R8CbA1S11.9$FbABS1tYstA2UCk_7opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "FcjI5UbvwSS3fvP_7", { "entities" : qUnion([vhgLwVXHNoExZp_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FcjI5UbvwSS3fvP_7(id));
        features.FXSylaQsyDBWs49_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xVeapGmcFeJySr_query;
                    xVeapGmcFeJySr_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc8csPF6K0gs39q_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xrtO1zHxTacTC0M5R4R5R6R7R8RaRbRcRdSc$mWX5nnR2aJ4bR4R5R6R7R8CbA1S11.9$FbABS1tYstA2UCk_7opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "FXSylaQsyDBWs49_7", { "entities" : qUnion([xVeapGmcFeJySr_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FXSylaQsyDBWs49_7(id));
        features.FOG8HgUvCqhADYb_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ltIxnBRhPmFdvc_query;
                    ltIxnBRhPmFdvc_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc8csPF6K0gs39q_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$0q0aozRihB75R4R5R6R7S7$isStartFR8CbA1S11.9$FbABS1tYstA2UCk_7opExtrudeRbS8$CAP_EDGE",id);
                    var vdbyPTJAEiBpPx_query;
                    vdbyPTJAEiBpPx_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc8csPF6K0gs39q_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$0q0aozRihB75R4R5R6R7S7$isStartTR8CbA1S11.9$FbABS1tYstA2UCk_7opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FOG8HgUvCqhADYb_7", { "entities" : qUnion([ltIxnBRhPmFdvc_query, vdbyPTJAEiBpPx_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FOG8HgUvCqhADYb_7(id));
        features.F3kD9DCPoFYeHa5_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WvJOZhkpFlOHpp_query;
                    WvJOZhkpFlOHpp_query=qCompressed(1.0,"&531$eJx9VNtyozgQ/Rnty1bZZclczCPGgiEeDJbIJMwLJUDYmIAcUMaXr19BMt5kNtkHIUCt7nOOTuuvpQ62L7y7BDrNQMG76hcv3E40NnJmgU5m42xQiEBR9azJqt0Lk5VoV0wyGwbovyvx5cgpnIOQ+J6/sb+nKxzhzQpvnIRaQHTVrmrZU28bQwHKAG9lJS/DriUD+PZBNYBXHlao9lUvRff6cwEcgu3YDzdqQRx5N5b0iyUCfmFDCuHUAG5PQ+mVCcsbr61hqp+qjodHVf15oDomKgBd49j5luJN7McJ5aCvucz3rwD8guYqUU8iufFIso3iMBNSimYURScGMcmCWCQjOSkIpxM4n86BFMf/WdfAEy/lFwG5IpuFuL5ekPM0/ypoCqcF0MKLuZttO4c6v2ayq5qwLPtjV7W7L3Oz+eNPgdj2RLBFdMdU2rq2g4c4aoKqp5J10iWWk79KaAFXeCwRNrt/cEVe16kujvgsu5eCk3w4BDtKhwyqoklmw5PC2Xv7uCzn/W8PfcT1u4ip2OhT9TLhwK2fo4Xg7dkvfrgPh9R4S/V3w7sdd6+76M5eI4uV8GSTFN6IGUEQ1GJ5f30mqz8qTJA5naCFGpYaTI1sqrg2g1JSkTCBH0TE38SfYSTIuGk+gTmQp/P1sTYPMUoO76OYikIZgUMnEETmRLPVvCCIqyjIxzBYxl9AGrijOXDX9dbx961x+B7eNd5ID6G3pDMbKmja26ktw1XyjmM5LYHrce0alne0+iGWd1XDJHdE2/Jc9Ux4VER1sLoPgoSgoSnxY4zJx6a8IVV6Vm0vWZvzDWtUDwP4AbilfCGOEZOSd61KrAEnjP7d/sE+p31gzQ14/uZvMrZPTXFcCvHEWTsCCjDx8Kj4e+Xg5z4Z7JEv8j5yjfVs18+t59S8GeC8Pvxcr6tHEXP8CZJR3sxeUiiTXtro3qmHzerWoQ84ikcP/+kbzVTWnGgQZDfEFlA+wYRiJ/4H1yuVEg==",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "F3kD9DCPoFYeHa5_7", { "entities" : qUnion([WvJOZhkpFlOHpp_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F3kD9DCPoFYeHa5_7(id));
        features.FRd1rTqclUtN3to_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var FFbhtXGiWhDQBf_query;
                    FFbhtXGiWhDQBf_query=qCompressed(1.0,"&207$eJxtkUtzgjAUhf9Muu0YLCLLEIPNUFFvcFq7YSCJmraCQnz11xfQaTvTLnMf537n5C5w0fygq8tkIHKUf+hCaRVW5ZZg2pu4AjtImTrb5mZ9yKwpi1FmM4Inzt9OctlpgftoCnzMY/KUjtiMxSMW06XwUVmZtSmyj5o4nXCGdGGNvbRbQYbY90M8IDYas4ZmY2pbVtfiEFFgJOHTuGmUO111J7kKHMQVwQLj+wEK5VDWs3AQ9dZ139+n3slUerprru9bi52QQiJiCX1MWZzwZCk0qt+1lZsrAFdCouPlM5yEUTj35WvLCi4MwIMh+JCDBAW6GTpHb69RZF7KRLOfASqvLD4KcxIIbJe1Jc6CvqdeuWNnWx2UBtmYF89slqQ3o7fYeWHLa+yA24jBgT48EAy4By71mmBCQtmNBHu/dLr6fxDyjbuL/HgSor86zloIusm2K111y8FT8z8dxBeITKaI",id);
                    annotation { "Feature Name" : "Chamfer 7" }
                    chamfer(context, id + "FRd1rTqclUtN3to_7", { "entities" : qUnion([FFbhtXGiWhDQBf_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FRd1rTqclUtN3to_7(id));
        features.FO9T91fOxh5UOsA_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xDtGWeygzsFuxe_query;
                    xDtGWeygzsFuxe_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc8csPF6K0gs39q_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$mWX5nnR2aJ4bC0M5R4R5R6R7R8RaRbRcRdSc$0q0aozRihB75R4R5R6R7R8CbA1S11.9$FbABS1tYstA2UCk_7opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 8" }
                    chamfer(context, id + "FO9T91fOxh5UOsA_7", { "entities" : qUnion([xDtGWeygzsFuxe_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "oppositeDirection" : true, "width2" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FO9T91fOxh5UOsA_7(id));
        features.FVRjzQKBBvmNxJN_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var LdIDKYipQKofBo_query;
                    LdIDKYipQKofBo_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc8csPF6K0gs39q_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$0q0aozRihB75C0M5R4R5R6R7R8RaRbRcRdSc$vyzFMFKFQ9cZR4R5R6R7R8CbA1S11.9$FbABS1tYstA2UCk_7opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 9" }
                    chamfer(context, id + "FVRjzQKBBvmNxJN_7", { "entities" : qUnion([LdIDKYipQKofBo_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FVRjzQKBBvmNxJN_7(id));
        features.Fu2nExnCVTsq8wB_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFu2nExnCVTsq8wB_7 = { "XEEhfWJ3yqWJ.bottom" : [0.0016524574160575872, 0.0035000000000000014, 1.0, 0.0, -0.016652457416057587, 0.013347542583942412], "XEEhfWJ3yqWJ.top" : [0.001659026369452473, 0.0, 1.0, 0.0, -0.016659026369452472, 0.013340973630547526], "XEEhfWJ3yqWJ.left" : [-0.015, 0.002222467213869094, 1.2246467991473532E-16, -1.0, -0.0012775327861309074, 0.002222467213869095], "XEEhfWJ3yqWJ.right" : [0.015, 0.0022224672138690953, 1.2246467991473532E-16, -1.0, -0.001277532786130906, 0.002222467213869096] };
                    {
                    }
                    var dpbQMsQODWpNuY_query;
                    dpbQMsQODWpNuY_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Sketch 9" }
                    var sketch = newSketch(context, id + "Fu2nExnCVTsq8wB_7", { "sketchPlane" : qUnion([dpbQMsQODWpNuY_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "XEEhfWJ3yqWJ.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XEEhfWJ3yqWJ.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XEEhfWJ3yqWJ.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XEEhfWJ3yqWJ.right", { "construction" : false, "index" : "0" });
                    {
                        var hKVOrOJhdhbtUj_query;
                        hKVOrOJhdhbtUj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "XEEhfWJ3yqWJ.oppositeSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.top.end", "externalSecond" : qUnion([hKVOrOJhdhbtUj_query]) });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.top", "localSecond" : "XEEhfWJ3yqWJ.left" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.bottom", "localSecond" : "XEEhfWJ3yqWJ.top" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.left", "localSecond" : "XEEhfWJ3yqWJ.right" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.top" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.bottom.start", "localSecond" : "XEEhfWJ3yqWJ.left.start" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.bottom.end", "localSecond" : "XEEhfWJ3yqWJ.right.start" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.top.start", "localSecond" : "XEEhfWJ3yqWJ.left.end" });
                    }
                    {
                        skConstraint(sketch, "XEEhfWJ3yqWJ.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.top.end", "localSecond" : "XEEhfWJ3yqWJ.right.end" });
                    }
                    {
                        var DkIUkpXaIUBxZo_query;
                        DkIUkpXaIUBxZo_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "lIamN5fIUFXb", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "externalEntity1" : qUnion([DkIUkpXaIUBxZo_query]), "localEntity2" : "XEEhfWJ3yqWJ.top" });
                    }
                    {
                        skConstraint(sketch, "pNUaP9rF7Tmx", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(30 * millimeter), 'expression' : "30 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -0.15167114580627425, "labelDistance" : -0.005125684663653373 * meter });
                    }
                    {
                        skConstraint(sketch, "d8oaaMjDe0Qy", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "XEEhfWJ3yqWJ.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 1.501495061927055, "labelDistance" : 0.0035323450714349787 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFu2nExnCVTsq8wB_7);
                    skSolve(sketch);
                }
            };
        try(features.Fu2nExnCVTsq8wB_7(id));
        features.Fkzdg6g1ZLdQ9fS_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WExMbSmYGfnUOu_query;
                    WExMbSmYGfnUOu_query = qSketchRegion(id + "Fu2nExnCVTsq8wB_7", true);
                    var zsImlHpSxpIavr_query;
                    zsImlHpSxpIavr_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FQiyvkcFTy35uPx_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$arABrKW9AWz63R4C6S4$FACER6R7R8CbA1S11.9$F7vvvue4Q9o7PZ0_7opExtrudeRbSa$SWEPT_FACE",id);
                    var CkHEaaoIHfhNUJ_query;
                    CkHEaaoIHfhNUJ_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    annotation { "Feature Name" : "Extrude 8" }
                    extrude(context, id + "Fkzdg6g1ZLdQ9fS_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([WExMbSmYGfnUOu_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([zsImlHpSxpIavr_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([CkHEaaoIHfhNUJ_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fkzdg6g1ZLdQ9fS_7(id));
        features.FlHsjlqVBK3Gi9b_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFlHsjlqVBK3Gi9b_7 = { "XKqLnX1D3JPC.bottom" : [-6.938893903907228E-18, 0.003000000000000001, 1.0, 0.0, -0.015, 0.015], "XKqLnX1D3JPC.top" : [-6.938893903907228E-18, 0.001499999999999999, 1.0, 0.0, -0.015, 0.015], "XKqLnX1D3JPC.left" : [-0.015000000000000006, 0.0024782148879663526, 0.0, -1.0, -5.217851120336483E-4, 9.782148879663537E-4], "XKqLnX1D3JPC.right" : [0.014999999999999993, 0.0024782148879663526, 0.0, -1.0, -5.217851120336483E-4, 9.782148879663537E-4] };
                    {
                    }
                    var qCsQgFIaLsrLrE_query;
                    qCsQgFIaLsrLrE_query=qCompressed(1.0,"&298$eJx9UV1vozAQ/DN7j4lqPsOjISZH23zZ6HLtCyLYSawkmIChob++Jqmqq07qm72zMzuz+yt0Yd2Kup+7bAtc1LITPK7VGVvRg6khC7hs8vNW7ttcS1VOc51jNLf+R9K+EgzZsKTJLFng52xKVmQxJYvohQWgarmXZX5qMLoJ5yBKLXU/sMIcyNeHOUCmM2LcHGSjVX0vTiCiBKfJcmEAVYn6NjLhoQUJx4ghNPYgXsu+OxZx2ttuu7pm/pusxbIy0y9DxJsQB/ZE0uh3RhZpkr4wAc1R6OJwN5BwVowR5DUO66dNgDfvnk3dyDemYhwR6tMJDaLiPjCA2O+6rhXOOlD+6vUh81VFrrpuuaCFScg2ZJVmA9FE9iga9kYtalMHO8MSqEu975IjAXFrleRaRn/S5jJ5CzOfFpRTYXx58JeQw27zaPeXzeNWaa3O32Uoyj+7R4iPbdCq+qnBgZPY6Z86XDBnO2gDI2fAmQ+yYTqvdfyPaTSB+PjO994evT7zdbBjg+vhZnh1i//F/ySNLH/sm/1tlTqJvFRVeH8YkgtzQmfkA2WG0QY=",id);
                    annotation { "Feature Name" : "Sketch 10" }
                    var sketch = newSketch(context, id + "FlHsjlqVBK3Gi9b_7", { "sketchPlane" : qUnion([qCsQgFIaLsrLrE_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "XKqLnX1D3JPC.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XKqLnX1D3JPC.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XKqLnX1D3JPC.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XKqLnX1D3JPC.right", { "construction" : false, "index" : "0" });
                    {
                        var mYVVIxVqEPUqyO_query;
                        mYVVIxVqEPUqyO_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu2nExnCVTsq8wB_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$XEEhfWJ3yqWJbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4C6S6$VERTEXR6R7S7$isStartFR8CbA1S11.9$Fkzdg6g1ZLdQ9fS_7opExtrudeRbSa$CAP_VERTEX",id);
                        skConstraint(sketch, "XKqLnX1D3JPC.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.bottom.start", "externalSecond" : qUnion([mYVVIxVqEPUqyO_query]) });
                    }
                    {
                        var TcoAtgHmdCdLVl_query;
                        TcoAtgHmdCdLVl_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu2nExnCVTsq8wB_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$XEEhfWJ3yqWJrightR4R5R6R7S7$isStartFR8CbA1S11.9$Fkzdg6g1ZLdQ9fS_7opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XKqLnX1D3JPC.oppositeSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.top.end", "externalSecond" : qUnion([TcoAtgHmdCdLVl_query]) });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.top", "localSecond" : "XKqLnX1D3JPC.left" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.bottom", "localSecond" : "XKqLnX1D3JPC.top" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.left", "localSecond" : "XKqLnX1D3JPC.right" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.top" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.bottom.start", "localSecond" : "XKqLnX1D3JPC.left.start" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.bottom.end", "localSecond" : "XKqLnX1D3JPC.right.start" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.top.start", "localSecond" : "XKqLnX1D3JPC.left.end" });
                    }
                    {
                        skConstraint(sketch, "XKqLnX1D3JPC.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.top.end", "localSecond" : "XKqLnX1D3JPC.right.end" });
                    }
                    {
                        skConstraint(sketch, "5zACPJPH3zhG", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "XKqLnX1D3JPC.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.7611137466676609, "labelDistance" : -0.0032886079072612963 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFlHsjlqVBK3Gi9b_7);
                    skSolve(sketch);
                }
            };
        try(features.FlHsjlqVBK3Gi9b_7(id));
        features.FptU7fRO6hQkqAZ_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CFvlvKPPXPmBxK_query;
                    CFvlvKPPXPmBxK_query = qSketchRegion(id + "FlHsjlqVBK3Gi9b_7", true);
                    var cUoiLgHfNMUbJx_query;
                    cUoiLgHfNMUbJx_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    annotation { "Feature Name" : "Extrude 9" }
                    extrude(context, id + "FptU7fRO6hQkqAZ_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([CFvlvKPPXPmBxK_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([cUoiLgHfNMUbJx_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FptU7fRO6hQkqAZ_7(id));
        features.Fef787hdvAckPKa_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var oqMIBcbVdvKMCt_query;
                    oqMIBcbVdvKMCt_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromA2C0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomR5C7S4$FACER7R8R9CcA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRcSa$SWEPT_FACEC0M5R1A1M2R2R3R4A1C0M5R5R6R7R8R9CcA1S11.-e$Fu2nExnCVTsq8wB_7RcRdReSc.-14$XEEhfWJ3yqWJR5R14R7R8R9CcA1S11.-18$Fkzdg6g1ZLdQ9fS_7RcR17R5R6R7R8R9CcA1S-1f.7.9$booleanopBooleanRcS9$INTERSECT",id);
                    annotation { "Feature Name" : "Chamfer 10" }
                    chamfer(context, id + "Fef787hdvAckPKa_7", { "entities" : qUnion([oqMIBcbVdvKMCt_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fef787hdvAckPKa_7(id));
        features.FLNgObyiXsxehgi_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var rPwRqiWnhYceIf_query;
                    rPwRqiWnhYceIf_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FlHsjlqVBK3Gi9b_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$XKqLnX1D3JPCbottomR4R5R6R7S7$isStartFR8CbA1S11.9$FptU7fRO6hQkqAZ_7opExtrudeRbS8$CAP_EDGE",id);
                    var jVCSyIYFloBRpM_query;
                    jVCSyIYFloBRpM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FlHsjlqVBK3Gi9b_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$XKqLnX1D3JPCtopR4R5R6R7S7$isStartFR8CbA1S11.9$FptU7fRO6hQkqAZ_7opExtrudeRbS8$CAP_EDGE",id);
                    var PukthXEOJVuGgo_query;
                    PukthXEOJVuGgo_query=qCompressed(1.0,"&34b$eJx9kVtzokAQhf9M76OWAwLyCDgYvCDOsNH4YqGMyqoMl8FIfn0GzKZMtjYPFAzd5/TXZ37ZGiwqVtQzjW4hZkVyZbFb8IulOL2ZRnr3N0UKxEkZXbbJoYpEwtNhJCILzZR/K2GdMYpUmBNv5PnWdDPEAfaH2HdeqAm8SA5JGp1LC7XGEbBUJKJuVHYE+PNA+4CHIyypjkkpeHH/OQCHYCv05r4s8IwV7UgvthXwYgtRhLo6uIukvp52blirWhXcNsZrUrB5JqfnzaqtUQx0gkPnaYP90AtfKIPyxMTueAfwYrrrIogKyy4mS9Navukq0RxDQrmWg4lBBsR0dveBJrjG9XqtWH9hciNY9zYGz/BNFFXMyE5uSJc4CDeNUK6sE9TkRhSikr7Vb1PWiP7VssPArZQU31LnOSzzwau9MciOxIRJLh1WGB/3y7Fa58vxlgvBL19tCIo+ujso7qogePZTQx/ObC9+6tBAXttRyDLqN3VqQFJSERXCfYBGA3BPb/FBP6D1NF6Ye9pQN3dmBe36n/oPUUcxuobMb8v5mUUpz+z7hxRpMMNkhFuox8DQ/wM7P5V/zvmzPVFHibl9CKyj9GA1yafpCg3VceB8x/jLnonfxp7M9ePilFvr1gAZ32Z1VEX6RfLZgsQ0wfNDTCh2wnc9fAJF",id);
                    annotation { "Feature Name" : "Chamfer 11" }
                    chamfer(context, id + "FLNgObyiXsxehgi_7", { "entities" : qUnion([rPwRqiWnhYceIf_query, jVCSyIYFloBRpM_query, PukthXEOJVuGgo_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FLNgObyiXsxehgi_7(id));
        features.FlxmFAHGihrgOJG_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var BIagDHRUFaQTQJ_query;
                    BIagDHRUFaQTQJ_query=qCompressed(1.0,"&2ee$eJx9UV1zmzAQ/DPXR3ssMGAeBRap6hhjiY7HeWFk0MSqEyDiIya/vsJuMk0y4zfp9vZ29+5H4MC2k3pYO/wAhdSql0Wkq2dshzNTQxYUqhHPB/XYiVZV5VK0AqO19R1Jh1pyZMOG0Tsa4/tsSRISL0kc7rkPlVaPqhRPDUaXwQJk2ap2GFmBAPLx4XMgyzti3BxV01b6WlxAyAhO6SY2QFVLfZGkRWABLTDiCE1diLZq6E95lA620yXnzHtVWm5qo/4yRrwMKoCvSBr+zEic0nTPJTQn2ebHqwFa8HyKQGgc6NXOx7s312JO6BlTEQ4J89iC+WF+FfQh8vq+7+R861de8jDLvKom51Z3hWS5Sch3JEmzkWgiuwyNe2MWs9kcu+MSmMPc60h2YDkrmOQTZBv92U0UMXSrwQKEbsPWbdg2EJqPGPdANbwVuo1MG3JNKnMInLxncj5l+qL6vqaJhCjq6ct5//C7WTivJyvz/gnm0PTDhh5/rdbJ/PAh+x8XLSCKN3X5h83EQNHb6f5CRt4XnYklpp65yKGqnqQoqzq4PoxjH2icEsZJmP4FMEjklw==",id);
                    annotation { "Feature Name" : "Chamfer 12" }
                    chamfer(context, id + "FlxmFAHGihrgOJG_7", { "entities" : qUnion([BIagDHRUFaQTQJ_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "width1" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "oppositeDirection" : true, "width2" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FlxmFAHGihrgOJG_7(id));
        features.FoYgcZSL7Ae33Xo_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var GPylDeDNqcdvPu_query;
                    GPylDeDNqcdvPu_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FQiyvkcFTy35uPx_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$arABrKW9AWz65R4R5R6R7S7$isStartFR8CbA1S11.9$F7vvvue4Q9o7PZ0_7opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 15" }
                    chamfer(context, id + "FoYgcZSL7Ae33Xo_7", { "entities" : qUnion([GPylDeDNqcdvPu_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FoYgcZSL7Ae33Xo_7(id));
        features.FHekieWOleZhX2e_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var VfIQhzbHOFMdZL_query;
                    VfIQhzbHOFMdZL_query=qCompressed(1.0,"&2d7$eJyFUduOmzAU/Bn3cVcYAoRHQ0yC0nXAdpSmL8gBa9e5mZpLNvv1NUlVdbVS+ugzZ+bMjL/FPih6aa4vPtuBWho1yDo1+oTcxLEz6IJateK0U6+96JQ+z0QnEHxxvyL82kgGPbCi2Twj6Hs5wzkmM0ySLYuANupVncWxRfAmLIA8d6q7jqxYAPz3wSYAz+bYunlTbafNfTgFCcWIZytiAd1IczuZ1bELshpBBuFzAFI1b4ibF2gjfuhqXToXZeSqsdd/jRFvQjVgS8yTRYkJz/iWSdAeZFe93Q1kNauePbC+OD1aOftFqkWnG+onobWVogTTkE5plFT3kxFIw8uekD3BYrfn62Xp6Aa/d6avJa1sRrbBOS9Hog0dUDg2R13q0QkKxhqoT4PPkk8SpIW6Docq5VfP7/P3MqQVram0ziAQBsVmuYnQ5iNwPitQKP4sPsHarsLHsPsIdgF8SLf4//iexeBkBFkIVMs6Ybr0n5xwassbhqGXkyLSYf7TGYOOH43yW2Nfu7F1F83iyOPET0/xcNiWU93EWh+lOFtqBDLCMWU44b8Bq+rfcA==",id);
                    annotation { "Feature Name" : "Chamfer 13" }
                    chamfer(context, id + "FHekieWOleZhX2e_7", { "entities" : qUnion([VfIQhzbHOFMdZL_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "width1" : { 'value' : try(0.6 * millimeter), 'expression' : "0.6 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FHekieWOleZhX2e_7(id));
        features.FbfK8XpyhdGEDsq_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var DKwVZFwvlQJRhR_query;
                    DKwVZFwvlQJRhR_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    var yPoDRBEOxJGXCW_query;
                    yPoDRBEOxJGXCW_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$sRPtNGRYQPTOleftR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    var snoMHbYrBwLBzN_query;
                    snoMHbYrBwLBzN_query=qCompressed(1.0,"&2b7$eJx9kk1zmzAQhv+MeqzHAgP2EWNBmcaAV3QSemEEyLaGD1EhN3F/fWWcaQ4Z97jad3fffVZftg46XLi67l1aoarjQ8ObUMnex8Fy71BsoUZMrK/E6cK0kMOOaebjvfU5k19HTrGNUoijOPGfyh3JSLIjSVDQDZJKnMTAusm35sYM8UELfb1VbRki/wK6QmQXEePmLCYt1f1xjQIgfh6niUnIkat5ZNxsLRQ3PqYYL1wUTjTV0bFgdR8NLS6dV6F4Oprpv24rzo0aRL+TPPhWkiSP84JyNLVc1+e7gbihtWk0QaaTCIpDlqeV1Fr2N8/ggAserGEDFdTQAKdfsb1YoY4f9UcyqO9+NiiUESukz348h7Ju29KRI3nT6tJwqA0A+kyyvHxf9h19PGg5o3cB3zCDBTasfBMt/2PBRlqOgK0HktoQrVLS/rlaQWc/Ei3wokGr9OqdlgcV0OD3UivRp8fjNCoxnB72ZvbLT2mxwyuQDTiBZw4Y+gG56aiHxEQ1Uzo0Jdgza5tD+lk5Cz4RW6NwszuI8/ltNeReKrPSlWMouo7rGdj2yfynGdhfLRbdCw==",id);
                    var JujLouhxhSwyYM_query;
                    JujLouhxhSwyYM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    var FqkeQSDznWZUrA_query;
                    FqkeQSDznWZUrA_query=qCompressed(1.0,"&2d9$eJx9kk1zmzAQhv+MeqzHAgPmiEFQpjFgiU5CL4wA2dbwISLkOuTXV8aZ9pBxjqt9d/fdZ/VtZ4HDhcl5b5MKVB0bGtaEUvQe9Nd7i0ADNHyifcVPF6q4GAKqqAf3xudMPo+MQBOkOI7ixHsqA5ShJECJXxAXCMlPfKDd5BlLYwrYoLiab1U7CtC/gGwACiKk3Zz5pIS8P26Bj5GXx2miE2JkchkZNzsDxI0HCYQrG4QTSVV0LGjdR0MLS+vKJUtHPf31tuLSqAHkJ8r9HyVK8jgvCANTy1R9vhuIG1LrRhPOVBLh4pDlaSWUEv3NM7awjR28xS6ucI0bzEgNBji/Xt8LEyXF8F/g13dPLghFRAvh0V/PoajbtrTEiN6UvDQM1xoCeUZZXn4s/IE/HpRY8NsY3lBjA5t44+lo/cDGd2iuTKDE+EV+Azp2VA/3QEGVovZ9NvzOfCRawVUDNunsnNYH6RP/z1pJ3qfH4zRKPpwe9qbmy29h0MMVIxdbvqNPHHo+uumIA/hEFJUq1CXQ0VD0qb2sXASfeG5B6AYHfj6/bYbcSUVW2mIMedcxteDcPekft+D8C2uH6Ag=",id);
                    var ARSyPmJOIfWjje_query;
                    ARSyPmJOIfWjje_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$n1yqwzY3ENYnR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    var GasIUWQtZjiDyd_query;
                    GasIUWQtZjiDyd_query=qCompressed(1.0,"&2b7$eJx9UluTmjAU/jOnj3UMCugjYqBMV8ATOrv2hQkkakYkNMTu2l9fxJ3uw459zLl9t3xZubC9SHPdeKyCqpGtkCIy+hyQcLpxGXFAqJ6fK3W4cKt0u+aWB2TjfO4U104yMoMMkzhJg6dyTXOarmka7tgStFEH1fKmD5zxMAfZWmWvt60VB/rvweZA1zEd2BxVb7W5FxcQIg2KJEuHhu6kGSETsXIgEQFhhEw8iHqW2Xi/4/U5bk+kdF+VkVk3oP+6SRwPCWDfaRF+K2laJMWOSehP0tbHO4FEsHqArzJ6+nN1wmZ244oueujjApdYYY0CJasnZCJgnl39w3RrQhb+nlqjztl+33dGtYePlbC+s1tCpGO+0wH/8Rzp+nQqXd3RN2suQmI92MGeaV6U79Lfg0haq8cgPCQ309HBGc4D7yErD3rMbRrjbpsXWaWt1ecHw1+JmMzA6u4//Tk0cm+RTJE4jzCBz15+aodvX5Eu0Q39IcAoCOltjvmgema5sdGwQvxB6BBkkJfjwCePFhAt11t1PL7N28LPdF56uotU00g7WrR6Gv7TaNFfdRrdbQ==",id);
                    var JyqGAcbwknQHdC_query;
                    JyqGAcbwknQHdC_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 14" }
                    chamfer(context, id + "FbfK8XpyhdGEDsq_7", { "entities" : qUnion([DKwVZFwvlQJRhR_query, yPoDRBEOxJGXCW_query, snoMHbYrBwLBzN_query, JujLouhxhSwyYM_query, FqkeQSDznWZUrA_query, ARSyPmJOIfWjje_query, GasIUWQtZjiDyd_query, JyqGAcbwknQHdC_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "width1" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FbfK8XpyhdGEDsq_7(id));
        features.FLSumhVAtwwaMkm_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var lddhJXEFYsFwlZ_query;
                    lddhJXEFYsFwlZ_query=qCompressed(1.0,"&260$eJxlkN12ojAUhV8mc6nLBBG55CdYOoqa0NrODSuQqJkiQQhj7dNPgM6sNZ27JCd77+/sb74N9p1o7psFzQEXjfwleNSoi4eC2camEAEuW3bJ5aljWqoqZJp5cIP+n6T3WlBogS2JV3HirbMQ73AS4iR4pS5QjTzJipXtpzEDotJS33uVzwD+e6FzgMMVNjRn2WrVjI9LEBDspfE2MQNVi2aIjLmPQMw9SCGcLkAkV3WCdnvvwF5U8ZTNbrIR29qkX/sVByMO6HecBg8ZTtI4faUCtG9CF+cRIOa0MEZPt1nnbWc/HyLFcqW1uvTMxCYL4pAlcUlOCsKJoBNoTW1gVjtrYgeOYY+8AI+fgmLkWoKoS2ziFw6nCVk9WxlUdSTLUmhSmB78tWkp63VDCOzbJYhYZO7Bf2P/OE6EsUQVfq+C57S9Lm9+5nwCFdM5eMH4fDw8Wvfr4bEUR0NG4BcHF0RvH/y0OMEfa753jzRzVI3fddNxMUDRA96lA9SX+AlCU8foc6VKwSpV++PBqFwQJykmFAepKaKVXIToN18WwVg=",id);
                    var zOXuOrILxltLbh_query;
                    zOXuOrILxltLbh_query=qCompressed(1.0,"&260$eJxlkN12ojAUhV8mc6nLgIhc8hMsHUU9obWdGxaQqJkiQQhj7dNPgM6sNZ27JCd77+/sb56F9h1v7psFzRHjjfjFWdjIi2v4s41FsYGYaLNLLk5dpoSsgkxlLt4Y/0+Se80pNtEWolUUu+s0IDsSByT2X6mDZCNOosrK9tM4Q7xSQt17lZch8vdC54gEK6JpzqJVshkfl8gH4ibRNtYDWfNmiIyYZ6CIuZhiPF2gUKzq2Njt3UP2IoundHYTDd/WOv3arzgYMUS/k8R/SEmcRMkr5ah946o4jwARo4U2errNOnc7+/kQyiyXSslLzwwWLMCGJTiQQwEMOJ1gczpHJT8qsHxbo4euT8Y/fjFiLVHYxRZ4hc1oDKtnM8WyDkVZcgWFrsFb65LSXjdk4L5cMMCEuYv/Tf3jOOHa0qjIe+U/J+11efNS+5OnmFrohZDz8fBo3q+HR136WaMB/mLhoPDtg50WJ/xjzfbOkaa2rMm7ajrGByp6ILtkoPqSPzGMqa31uZQlzypZe+NBqxwUxQkBSvxEN9EKxgP8G0Z+wVc=",id);
                    annotation { "Feature Name" : "Fillet 5" }
                    fillet(context, id + "FLSumhVAtwwaMkm_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([lddhJXEFYsFwlZ_query, zOXuOrILxltLbh_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value });
                }
            };
        try(features.FLSumhVAtwwaMkm_7(id));
        features.F2oNRjt0oPpZU8d_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var zmvvIPgeOYqWsF_query;
                    zmvvIPgeOYqWsF_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomC0M5R4R5R6R7R8CbA1S11.-d$Fu2nExnCVTsq8wB_7RbRcRdSc.-13$XEEhfWJ3yqWJR4C6S4$FACER6R7R8CbA1S11.9$Fef787hdvAckPKa_7opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 7" }
                    fillet(context, id + "F2oNRjt0oPpZU8d_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([zmvvIPgeOYqWsF_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F2oNRjt0oPpZU8d_7(id));
        features.F7DUPfLLCvwKTkJ_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var XVLYHyzmchmynO_query;
                    XVLYHyzmchmynO_query=qCompressed(1.0,"&2af$eJxlkluXmjAUhf9M+uisBgTkETA4eAFN6OjMCwtMhFQlXGJH+usbwM50dd6Sk5y99/mSb64BdjfWdBuTZCC7sJIy6jfi6kDvu6pBDVDepteM57dUclHOU5k6cKN9PYm7ihGogwgHiyB01skcbVE4R6H3SmwgGp7zMr20g7BBUsBKyWXXd7kpQB8bMgVovkAqTcFbKZqxOAMeRk4cRKE6EBVrBsuAuhoIqAMJhE8m8C/P7c9L/eKu9AW3s8R65w2LKuVe9yMOQhSQFYq95wSFcRC/EgbaM5PHYgwQUHJUQodVvS4PcK4vt14mpBRXbGATW3hGLMBbItNG+tj2jqOzDfxK/rBOODKL3bl23hJLVOgumxtl+Nhnd7bJY6gH4qCU4kEiA5Q1/NcDu9bXMOwRYw3reDre+uv/aTphwL9pJbqX3kvc1rN3N7HwEVPM1AgTOAUHhIrTfql39X6JDc9SYH3HQ/+pwBnwz79pbubwbU139on0Mup5yB5t46TvGBNhqKsQmj72Y2gqM838pzRITqD1ZCkgmRAXlpaicseFkjTABuEF+jqJwrcO8yjr+KG9syLnPT6vSK8n1gxR3LX6RwPAP46B2YY=",id);
                    var BYuwlCPAtkyXBX_query;
                    BYuwlCPAtkyXBX_query=qCompressed(1.0,"&258$eJx9UdtymzAQ/ZntYzORuYVHLsKhdrCzohmnL4wA2ajBCIM8jf++AqeezmQmj9qze276FjrwfBbD5cllJZSt6GpRJ4M6BiS6NzOygFqO/FjKw5lrqbqYax6Qp8VnJL/0ghELNpgu0yxYFzHd0iymWfTKfFCDPMiOt+NM7DAOotNSX6arkAO9PZgNNF5S46aRo1bDdfgAEdIgTzeZAVQvhlkyrcMFpHVAGCF3LiTt4/i7Pb2EK2sp/bLw/shBbHqjfpoizkQ1sBXNo8eCZnmavzIB45vQVXM1kNasMkS71Wnd7Uhs/dhGpdJaHdFBFz18YB7IkWk+6AT9qLoq+5D0+qe3x43bPL+dgl+Fp3r6rodzLbCavAfb4iPUR8Vpp9W1YiRTnbhAC+3ARnI/1fNPDn0sscIaBftOrDsLtOq/wG1oxV5/seCA+YZGoxN5puckiOi8RGyTBol7MzsjN4r/cq6zw6a8yN34LpqDnHJGDT/uxWBOOYRr8+Fz0r9T9L5v",id);
                    var AUulWsoNoKvwuu_query;
                    AUulWsoNoKvwuu_query=qCompressed(1.0,"&258$eJx9kUtzmzAUhf/M7bKZyLzCkodwqB3sXNGM0w0jQDZqMMIgT+N/X4FTT2cyk6Xu65zv6FvowPNZDJcnl5VQtqKrRZ0M6hiQ6N7UyAJqOfJjKQ9nrqXqYq55QJ4Wnzv5pReMWLDBdJlmwbqI6ZZmMc2iV+aDGuRBdrwd58MO4yA6LfVl2go50NuD2UDjJTVuGjlqNVyLDxAhDfJ0k5mG6sUwS6Z1uIC0Dggj5M6FpH0cf7enl3BlLaVfFt4fOYhNb9RPE+J8qAa2onn0WNAsT/NXJmB8E7pqrgbSmlV3FuxWp3W3I7H1Yxtp1aODLnr4wDyQI9N80An6UXWV9SHp9U9vjxu3eX47Bb8KT/X0XQ/nWmA1GQ+2xQfRR75pp9U1XyRTlrhAC+3AnoL5p4U+llhhjYJ9J5aBK5XW6ojk/ospG1qx118MOGC+odHoRJ7JOQkiOg8R2wAhcW9+587txH+o6+ywKS9yN76L5iAn1Kjhx70YzCqHcG0+fIb9Cyh7vm8=",id);
                    var wdinHjggOEAPrh_query;
                    wdinHjggOEAPrh_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FlHsjlqVBK3Gi9b_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$XKqLnX1D3JPCtopR5R6R7R8S7$isStartFR9CcA1S11.9$FptU7fRO6hQkqAZ_7opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FLNgObyiXsxehgi_7opChamferRcSa$BLEND_EDGE",id);
                    var oKVvSPBGRxbOFP_query;
                    oKVvSPBGRxbOFP_query=qCompressed(1.0,"&3af$eJx9U113ojAQ/TPZRz0NCMgjYLBURU3YavvCARMkqxKEaKW/vgHdbj/O9oEDzMyde+dm8ss1wPLEqmZmkhSke1ZQRv1KHBzo3c0MFaOs4udbTGtjGF7fBGqA8jo5pHx7SiQXxSiRiQNn2vdM1JSMQB3McTAOQmcaj9AChSMUek/EBqLiW14k+/pGmgBWSC6bFuUmAL3/kAFAozFSqnJeS1Fdg0PgYeREwTxUCVGyqqMMqKuBgDqQQNg3gb/kzXm38aNGN06LS2y98IrNS8V+bMfvGlFAJijy7mMURkH0RBiod0xu8quAgJJNH4KkctxqsrKd1aupY9MbKlG+4yE8xDZOvBuhDXzrfD6f2GBpC2vxfBdbokQXWZ0ow1RNSFZoEcUtUI1sYq31Det4gA1n0LlsYutzy14G/JNWoEvhPUb1cfjixhammOFM6TLBGqE8Wz3ozXH1kAopxeFzGwzTW3UPsr4OpCh/KhiAPcvkTxUGUMeWS5WGRpsnFuA1kUkl/Q+ioXJi90q35hY+T+nSzkiruj0zZ9GN/46/gXrasG8p/1Ih9iwpROlePxTIADOEx6gT9dEw+H/D9vf1n/3x0Z3oY26nHwzraRCsJ8dpsYYj/WHhfZXxV3spf1sZnpv5cnd0nrsGcPiFq6frql+qng1QMm0QhBHCBHnRvzsVFFI4EOvJd52KZRpu52nD1/WF5Vve7oqXJ4eMVd2uuFN1V+J2898A6d0k6w==",id);
                    var rOgmQpEHncNFKx_query;
                    rOgmQpEHncNFKx_query=qCompressed(1.0,"&3af$eJx9U113ojAQ/TPZRz0NCMgjYLBURU3YavvCARMkqxKEaKW/vgHdbj/O9oEDzMyde+dm8ss1wPLEqmZmkhSke1ZQRv1KHBzo3c0MFaOs4udbTGtjGF7fBGqA8jo5pHx7SiQXxSiRiQNn2vdM1JSMQB3McTAOQmcaj9AChSMUek/EBqLiW14k+/pGmgBWSC6bFuUmAL3/kAFAozFSqnJeS1Fdg0PgYeREwTxUCVGyqqMMqKuBgDqQQNg3gb/kzXm38aNGN06LS2y98IrNS8V+bMfvGlFAJijy7mMURkH0RBiod0xu8quAgJJNH4KkctxqsrKd1aupY9MbKlG+4yE8xDZOvBuhDXzrfD6f2GBpC2vxfBdbokQXWZ0ow1RNSFZoEcUtUI1sYq31Det4gA1n0LlsYutzy14G/JNWoEvhPUb1cfjixhammOFM6TLBGqE8Wz3ozXH1kAopxeFzGwzTW3UPsr4OpCh/KhiAPcvkTxUGUMeWS5WGRpsnFuA1kUkl/Q+ioXJi90q35hY+T+nSzkiruj0zZ9GN/46/gXrasG8p/1Ih9iwpROlePxTIADOEx6gT9dEw+H/D9vf1n/3x0Z3oY26nHwzraRCsJ8dpsYYj/WHhfZXxV3spf1sZnpv5cnd0nrsGcPiFq6frql+qng1QMm0QhBHCBHnRvzsVFFI4EOt333Uqlmm4nacNX9cXlm95uytenhwyVnW74k7VXYnbzX8D3f8kug==",id);
                    annotation { "Feature Name" : "Fillet 8" }
                    fillet(context, id + "F7DUPfLLCvwKTkJ_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([XVLYHyzmchmynO_query, BYuwlCPAtkyXBX_query, AUulWsoNoKvwuu_query, wdinHjggOEAPrh_query, oKVvSPBGRxbOFP_query, rOgmQpEHncNFKx_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F7DUPfLLCvwKTkJ_7(id));
        features.FMy49QvOp3nenqW_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var pOFwjKQJTLTfeD_query;
                    pOFwjKQJTLTfeD_query=qCompressed(1.0,"&259$eJxtkFt3ojAURv/MmUddExDQRy7R4gU1YartCwtIlIxKuMRp7a+fIF3tWm3fkpyTffZ3fnkWbK+8ua0smgHjjfjH2bSRF9fwf+s3ZAATbXrJxPGaKiHLIFWpi1bG90p8qzhFJqxJOAsjd5kEeIOjAEf+E52AbMRRlOm5fQenwEsl1K375aWAPy50BDiYYW1TiFbJpn8cg0+wG4frSBdkxZv7yJB5BoTMRRShoQ3Tq1Hi19J/jNt6/OIlzoto+LrS0+su4h3EgC5w7D8kOIrD+IlyaE9c5UUvEDKaa9Ae4+Kwm5u3ejfPpFLy0jkTi9jEIWMyIRnJCSOcDpA5tEBHK9Rn1c97oQlMT2/saB/R85JtJweaOLLCr6q5Mk5yvQG6w5s46dLe8ajbKzGISUb9kr4jBxym54f277l+9BbmTEyyxHlXyYcDNIL9ol6WexSY843/xRl9SnPda8MPeKSdK/XHOZC1XWxPtft856Pxl96BgYaODphJeeZpKSuvP+hYFqwwmeH/lWG9Yg==",id);
                    var OXOeVjoLZIMWHM_query;
                    OXOeVjoLZIMWHM_query=qCompressed(1.0,"&258$eJxtkFt3ojAURv/MmUddE1CQRy7R4gU1YartCwtI1IxIuMRp7a+fIF3tWm3fkpyTffZ3fnlj2F55c1uNaQaMN+IfZ9NGXlzD/63fkAFMtOklE8drqoQsg1SlLloZ3yvxreIUmbAm4SyM3GUS4A2OAhz5T9QB2YijKNOifQenwEsl1K375aWAPy50BDiYYW1zEq2STf84AZ9gNw7XkS7Iijf3kSHzDAiZiyhCQwumV6PEr6X/GLf15MVL7BfR8HWlp9ddxDuIAV3g2H9IcBSH8RPl0J65yk+9QMhorkF7jE+H3dy81bt5JpWSl86ZjIlFbDIhDslIThjhdIDM4QgKflCfRT/vfRyYnt/Y0Tqi5yXbOgea2LLCr6q5Mk5yvQC6w5s46cLe6ahbKzGISUb9jr4jBxymxUP7t6gfvYU5E06W2O8m+XCARrBf1MtyjwJzvvG/KKNPZ657LfgBj7Rzpf7YB7K2Tttz7T7f+WjypXdgoKGtA2ZSFjwtZeX1Bx1rDCtMZvg/q+287g==",id);
                    annotation { "Feature Name" : "Fillet 9" }
                    fillet(context, id + "FMy49QvOp3nenqW_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([pOFwjKQJTLTfeD_query, OXOeVjoLZIMWHM_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FMy49QvOp3nenqW_7(id));
        features.FO5DGsawnNn5uPY_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFO5DGsawnNn5uPY_7 = { "QQbiEqmhd5FZ.bottom" : [0.008516869833692908, 0.013000000000000001, -1.0, -1.2246467991473532E-16, 0.03351686983369291, -0.0014831301663070888], "QQbiEqmhd5FZ.top" : [0.01648313016630709, 0.004000000000000002, -1.0, -1.2246467991473532E-16, 0.04148313016630709, 0.006483130166307095], "QQbiEqmhd5FZ.left" : [-0.025, 0.009702307870611548, 3.0616169978683826E-16, -1.0, -0.0032976921293884492, 0.005702307870611552], "QQbiEqmhd5FZ.right" : [0.009999999999999998, 0.009638434706255796, 3.0616169978683826E-16, -1.0, -0.0033615652937442047, 0.0056384347062557955] };
                    {
                    }
                    var zqdTWxclSZUXmR_query;
                    zqdTWxclSZUXmR_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$Uw0uAO0jHFoaleftR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Sketch 12" }
                    var sketch = newSketch(context, id + "FO5DGsawnNn5uPY_7", { "sketchPlane" : qUnion([zqdTWxclSZUXmR_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "QQbiEqmhd5FZ.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "QQbiEqmhd5FZ.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "QQbiEqmhd5FZ.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "QQbiEqmhd5FZ.right", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.top", "localSecond" : "QQbiEqmhd5FZ.left" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.bottom", "localSecond" : "QQbiEqmhd5FZ.top" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.left", "localSecond" : "QQbiEqmhd5FZ.right" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.top" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.bottom.start", "localSecond" : "QQbiEqmhd5FZ.left.start" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.bottom.end", "localSecond" : "QQbiEqmhd5FZ.right.start" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.top.start", "localSecond" : "QQbiEqmhd5FZ.left.end" });
                    }
                    {
                        skConstraint(sketch, "QQbiEqmhd5FZ.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.top.end", "localSecond" : "QQbiEqmhd5FZ.right.end" });
                    }
                    {
                        var xZPnKbZllqXpES_query;
                        xZPnKbZllqXpES_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FiGpN2PQAWaXocU_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$Uw0uAO0jHFoabottomR4C6S4$FACER6R7R8CbA1S11.9$F7wjNNjNEabjTUK_0opExtrudeRbSa$SWEPT_FACE",id);
                        var EmVgeVgqKRquHK_query;
                        EmVgeVgqKRquHK_query=qCompressed(1.0,"&20a$eJxlkUFzgjAQhf9MemyHoIgeAwZl1KgbrPXEBJJqLBKKYaz/vohO25ked9/s22/fPgUeWjeqvi4GPENZoUqpZFSbE8Ghs/A4dpHUZ3HK9L4RVptyLKwgeOH+V5JrpTjuoSXEk5iReTqmK8rGlIU7PkKm1ntdiuJM3M5YIFVaba+3qUAg+lPwPqLjCW1pDvpsTX1vDlEIlCTxkrWCqVTdrYxl4KJYEswxfhmgSE8q5q7WZCveTL5JnYuu1bJqt3/eTuyMJOIzmoTTlLIkTnZcofOHsvnhDhBLnrdGm4vTkKVznEZGZMZac7oxgwcD8GEII8ggBwmKP+PeSx8V6t3+imF+5xmhyL8cGTsyKrJjspmljqnol60bqSBvA+BbukrSx7GP6OPSmnv0gG8xgws96BMM2AEv9NtwIhLSBwX2//h0/X8QQxQ1zIMg9yVnMHntpdhUkS4KZbvZYN6+qGP4Boxypsc=",id);
                        skConstraint(sketch, "iyOb6JbJglwz", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(xZPnKbZllqXpES_query, EmVgeVgqKRquHK_query)]), "localSecond" : "QQbiEqmhd5FZ.left" });
                    }
                    {
                        var KpxTPmdfPYGBjL_query;
                        KpxTPmdfPYGBjL_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1AQD1GCJqxBk1wWk9MgFRD1dAQxvr3BZ3ppTMe39t9+3b3ZR7AtpPmtg6560GlWnEu1KETVulLLKxA7tr7j2S3RnJ3DCkjC0LRWx7jDaYxptGez0AbdVAXcWqRHznrgAuQF6vsbbiaC8B/A/cBxwvMCziq1mrzWE4hYhhlJKU9oBtp7i9JNfeAVMjlrjsKIVGLhnqbLXoXH7rc5c5VGZk2/ffvIc5dqAK+wlm0zDHNSLbnEtovacvjwwCpeNkL7a5Oh1KnXiZaFNpafR48M58FLGQTNmWCFaxkFX91vdEYrG6e4D6c5Kd9Qgig7+ZomR+FffgERXgg8QmollthbMKmUfHIOINkcq0prSkWRZ3tVrmjG/xjTVdJVgwtoU0+KPwC9m2Rlg==",id);
                        var dFgzAdozaUhIDZ_query;
                        dFgzAdozaUhIDZ_query=qCompressed(1.0,"&257$eJx9kUtzmzAUhf/M7bIZhMGPpYyFzSQRzhWeNitGgBrLxYiCGNf99RE48aYzWeq+zvmOvq1DeBlUd32eiwKKWjWVquLOnCmJPFcjPlS6l+dCvw3SatNspJWUPPv/d7JrqwSZQYrJNuH0Kd+wPeMbxqNXsQLT6TfdyLqfDodCgmqsttdxay2B3R8iALbZMufmqHtrultxCREymiUpdw3Tqm6STKq1D0lFiSDkYQ6x3rbc37/QH/KnKQ+5d9GdSlun/mdEnA5VIB5ZFu1yxrMkexUK+t/KlsebgaQS5UMAh4s30NQ77WIja/XLYohzXOBSLED3wsrOxriKypvuCuLF5cT5iTNZnLLDY+6Zlv213VApLEfndJ9/IH0EnDTW3AJGMoaJPs4woMGYzKcWrrDAEitU4juZObrCWGvOX4zMwJoWiffFSAjuG46OJ1q4nGMasWmIBI4Hyfxud+rcT3ySLiHeDUF6/kfCA9/2LMmJaWNd18q6TQnrJ/ffE+o7day9NQ==",id);
                        skConstraint(sketch, "mnkxl3XQzVqc", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(KpxTPmdfPYGBjL_query, dFgzAdozaUhIDZ_query)]), "localSecond" : "QQbiEqmhd5FZ.bottom" });
                    }
                    {
                        skConstraint(sketch, "RNUB4zc8LYWj", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-35 * millimeter), 'expression' : "-35 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4896208427476116, "labelDistance" : 0.003387239098548888 * meter });
                    }
                    {
                        skConstraint(sketch, "fIFXlMfXIBcQ", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "QQbiEqmhd5FZ.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(9 * millimeter), 'expression' : "9 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -0.5890460401447226, "labelDistance" : 0.004472630564123388 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFO5DGsawnNn5uPY_7);
                    skSolve(sketch);
                }
            };
        try(features.FO5DGsawnNn5uPY_7(id));
        features.F6abAOxs5vTqTed_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var OnAjNEiQqMlJlq_query;
                    OnAjNEiQqMlJlq_query = qSketchRegion(id + "FO5DGsawnNn5uPY_7", true);
                    var VzbRIVumkpNpcW_query;
                    VzbRIVumkpNpcW_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    annotation { "Feature Name" : "Extrude 11" }
                    extrude(context, id + "F6abAOxs5vTqTed_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([OnAjNEiQqMlJlq_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(15 * millimeter), 'expression' : "15 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([VzbRIVumkpNpcW_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F6abAOxs5vTqTed_7(id));
        features.FH2Ok5SkxCurcbK_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var axhjnCBeAjwGUQ_query;
                    axhjnCBeAjwGUQ_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO5DGsawnNn5uPY_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$QQbiEqmhd5FZleftR4R5R6R7S7$isStartFR8CbA1S11.9$F6abAOxs5vTqTed_7opExtrudeRbS8$CAP_EDGE",id);
                    var gusZZPXMyxZXrT_query;
                    gusZZPXMyxZXrT_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO5DGsawnNn5uPY_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$QQbiEqmhd5FZrightR4R5R6R7S7$isStartFR8CbA1S11.9$F6abAOxs5vTqTed_7opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Fillet 10" }
                    fillet(context, id + "FH2Ok5SkxCurcbK_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([axhjnCBeAjwGUQ_query, gusZZPXMyxZXrT_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FH2Ok5SkxCurcbK_7(id));
        features.FknPDDVxvBoi8Ay_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ZZhWGPbRKYJKxm_query;
                    ZZhWGPbRKYJKxm_query=qCompressed(1.0,"&24d$eJxlUd2SmjAUfpn0sjuGFdHLCIky7gZMcLb2hgkkXaNIEELVt29Ap53pXp5z5vs935Y+2Paqvb/PeAGKStVSSdKaM4LhxO2gB6TuxLnQn72w2tSRsALBd+/rJbs3isNXkLB4FVP0lkc4xTTCNNzzBTCt/tS1qLqR2OcCqNpqex9QSwHw34FPAY5W2Lk56M6a9rGcg5BhlMUJdQfTqHaUjOXSA7FEkEP4MgMk8aNVJ641rf0+3efBVbcqaZz6ZYg4EknANzgL1zmmWZztuQLdSdny8DAQS16+uEa2hcaX80H65KfzfbDMZzMWsDkPgO64Fa0lbBGWD+EFIDNRoOTW+b+zS6ZkHpgG32zbS8XKwTpK82emZ8Nxbc2jCAaHNpnHXtn0uXlq/RP4rgDRq4Z66RZ9iB+m3OUTVjLJlHM7BbvrpEfJ5LgmRlTqlzMbBq5FgkL8Hw+cAxJcj5QeKRbFMdttBiL3C/6B0ywfEV/UHWbtJSefn25h35bFZohHdFUpO2KXb+7LY74/Xcm8rw==",id);
                    annotation { "Feature Name" : "Fillet 11" }
                    fillet(context, id + "FknPDDVxvBoi8Ay_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([ZZhWGPbRKYJKxm_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FknPDDVxvBoi8Ay_7(id));
        features.FLtUY9lfGIzd4Cn_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var trmaFFMlIGKSSt_query;
                    trmaFFMlIGKSSt_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO5DGsawnNn5uPY_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$QQbiEqmhd5FZbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F6abAOxs5vTqTed_7opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 12" }
                    fillet(context, id + "FLtUY9lfGIzd4Cn_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([trmaFFMlIGKSSt_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FLtUY9lfGIzd4Cn_7(id));
        features.FkKcPocdl3Sha5o_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var fURVXLYupzmzrr_query;
                    fURVXLYupzmzrr_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO5DGsawnNn5uPY_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$QQbiEqmhd5FZtopR4R5R6R7S7$isStartFR8CbA1S11.9$F6abAOxs5vTqTed_7opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 16" }
                    chamfer(context, id + "FkKcPocdl3Sha5o_7", { "entities" : qUnion([fURVXLYupzmzrr_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FkKcPocdl3Sha5o_7(id));
        features.FU5083DKmvxqwBe_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var AyrrzIdyLDUCzk_query;
                    AyrrzIdyLDUCzk_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO5DGsawnNn5uPY_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$QQbiEqmhd5FZtopR4C6S4$FACER6R7R8CbA1S11.9$FkKcPocdl3Sha5o_7opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 13" }
                    fillet(context, id + "FU5083DKmvxqwBe_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([AyrrzIdyLDUCzk_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FU5083DKmvxqwBe_7(id));
        features.FNHDZYTOsEtE1WC_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BIYjfBLgosfGhV_query;
                    BIYjfBLgosfGhV_query=qCompressed(1.0,"&222$eJxlkN1u4jAQhV9m9rIoDoTApUkcGnXrgG3EsjeRE3uLWYhDfkp5+zpEqrTdO3tG5zvnzI9VANteN/fXgBegdGPetUoae8F+5LkZ8kGZVl4K89bLztgqlp3E6NX/fyPuteZoChlL1ynFP/OYbAiNCY0OfAm2MW+mkucWowdYgq46090H1UoC+frwGZB4TVyao2k724zDBUSMYJFm1C1srZuHZapWPqQKI47QZA6JWdfU32zxXv6y5S73bqbRWe3cr0PFB0gBfyEies4JFak4cA3tX92VxzFAqng5mcHu5vU4807PiZVn/adjQRS6XAmOCAvZgi2jcvRcQhLeTpSeKJHFSexecs/W5KNreqVZ6UryPdmIfBAOrRkaTsd8NmWz8Q4sYPN/kU8akiyI1628VbQK+s0hD1nJFNMu2hS228KQ6+WoguR3Z2unR7NvALSAZC4LnH20wbu4Cq0eBBR+M3vyvUnoKhTWnrWsbL0aHy74ElIqCOMkEp8IWq4l",id);
                    annotation { "Feature Name" : "Chamfer 17" }
                    chamfer(context, id + "FNHDZYTOsEtE1WC_7", { "entities" : qUnion([BIYjfBLgosfGhV_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(0.8 * millimeter), 'expression' : "0.8 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FNHDZYTOsEtE1WC_7(id));
        features.FvnckttFMnAYDiO_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var hbZHMHmGOSyyFr_query;
                    hbZHMHmGOSyyFr_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    var eAqNxnQmiXebln_query;
                    eAqNxnQmiXebln_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbY50mAuKRR9TUCjZh6tgLE0yqGYVQiGP11xdkppfOeNz9dr/XU+jC+1k115XLEQapW1EWen8WVpsqFlYEaIX/I9m1VhyNIWV0TpPgLY/JmiQxSaItn4Jp9F5X4tQGTvTSEQtQldX22n+FAsjfwB0g8ZzwAg66taYZlj5EjAQZTZMOMLVq7pJUhhioDBBHaOTBTODJ7LX4WBof28stxxfdqLTu1L/7OHciCXxJsmiRkySj2ZYraI/K7g6DASr5riNC72iRen6F6CYtjLWm7D0zh7nMYxPmM8EKtmOSPyM8GoM19QPcgZP6sg8OXOi6OVjmRF4XPkzj7XAUFUOwKczKU3C72Pmnjkt1DHJsavJjm7NUrOia5BuyzvL+8RdOAI6J",id);
                    annotation { "Feature Name" : "Boolean 3" }
                    booleanBodies(context, id + "FvnckttFMnAYDiO_7", { "operationType" : BooleanOperationType.UNION, "tools" : qUnion([hbZHMHmGOSyyFr_query, eAqNxnQmiXebln_query]), "targets" : qUnion([]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FvnckttFMnAYDiO_7(id));
        features.F6dIjcJ7wVBYvNb_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var aIgDxPnvXQAOQV_query;
                    aIgDxPnvXQAOQV_query=qCompressed(1.0,"&245$eJxlkUFzmzAUhP+MemzHUsDGRwESponBlnAc98LISE1UA6Igx7F/fQWe6UwmR+nN7n773rfQB9uz6q/rOT8CqXr9riTtTYNRNFv7HCIg9SCao349C6tNGwsrMFyjr5Pi2ikOH0DO0iTN8FMZkw3JYpJFB74EptevuhX1gOFkLIBqrbbXURUKQP4/uAdInBBH86YHa/r7ZwAiRnCR5pkbmE71U2QqQwRSiSGH8MccUIEW9Ofx+dEEyF5uJbroXuWdS/87VpyMJOCPpIhWJcmKtDhwBYaTstXbHSCVvHJGcAtX+TxoYbrPj8Za0zA/WjgyiiPCFixgy6i6py4BbWp8u9jkl44bdcIlMh35sP1ZKla5mnxPNkU5CsfeDI7LY4g9MO++Ceaz+WfL7wpQnXQZ2mzxXryYalfOWMUkUw7OA7vL7Izz2Z8VNaJWv60zgN5nhwDQ1dnLmxv0d1kykLSEpqO6rpWdmMInd5iJ6Wu6K/TeVidr6brFh1jn5cJ0oTG1Eq0TL0GaFYRxEhVuH4OWKob/AH42uV0=",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "F6dIjcJ7wVBYvNb_7", { "entities" : qUnion([aIgDxPnvXQAOQV_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F6dIjcJ7wVBYvNb_7(id));
        features.F2TZRrDa23lii9e_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF2TZRrDa23lii9e_7 = { "c0g14PjpVXH8.bottom" : [-0.008150218725273049, 0.024500000000000015, -1.0, -3.8549410577262346E-16, 0.00734978127472696, -0.023650218725273044], "c0g14PjpVXH8.left" : [-0.0155, -0.0018225731328129788, -2.5699607051508244E-16, 1.0, 0.02632257313281299, -0.022677426867187014], "c0g14PjpVXH8.right" : [0.015500000000000003, -0.0018225731328129675, -2.5699607051508244E-16, 1.0, 0.02632257313281299, -0.022677426867187035], "FV6U53s33f0Z.0.visualSharp" : [-0.015500000000000009, 0.02450000000000001], "h4dr3riNBByO.0.visualSharp" : [0.015499999999999995, 0.024500000000000025], "UgPm5EkRB9MK" : [0.036974577782436055, -0.003025422217563946, 0.7071067811865475, 0.7071067811865477, -0.03249095948971667, -0.03036963914615701], "rY06oKg1H0Lx" : [-0.03696779815813118, -0.0030322018418688125, -0.7071067811865476, 0.7071067811865475, -0.03248137165307692, -0.03036005130951727], "1439e6dm7soW" : [0.02492641957421787, -0.025999999999999995, 1.0, 2.220446049250313E-16, -0.03892641957421787, -0.010926419574217874] };
                    {
                    }
                    var TkjsaSdGwFZaoH_query;
                    TkjsaSdGwFZaoH_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 13" }
                    var sketch = newSketch(context, id + "F2TZRrDa23lii9e_7", { "sketchPlane" : qUnion([TkjsaSdGwFZaoH_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "c0g14PjpVXH8.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "c0g14PjpVXH8.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "c0g14PjpVXH8.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "FV6U53s33f0Z.0.visualSharp", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "h4dr3riNBByO.0.visualSharp", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "UgPm5EkRB9MK", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "rY06oKg1H0Lx", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1439e6dm7soW", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "c0g14PjpVXH8.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "c0g14PjpVXH8.left", "localSecond" : "c0g14PjpVXH8.right" });
                    }
                    {
                        var NQkmXlrrWHogAp_query;
                        NQkmXlrrWHogAp_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFbayZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTMVwXBA==",id);
                        var dcARfkiukrXyTp_query;
                        dcARfkiukrXyTp_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$sRPtNGRYQPTOleftR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "GRSKxOHYbuEq", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(NQkmXlrrWHogAp_query, dcARfkiukrXyTp_query)]), "localSecond" : "c0g14PjpVXH8.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-2.5 * millimeter), 'expression' : "-2.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -1.9064285339358111, "labelDistance" : 0.003134577535092833 * meter });
                    }
                    {
                        var nGPbuwdsMxiGgm_query;
                        nGPbuwdsMxiGgm_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4C6S4$FACER6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_FACE",id);
                        var gbVTPretwuwAVW_query;
                        gbVTPretwuwAVW_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "GZqGWzwzUwAt", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(nGPbuwdsMxiGgm_query, gbVTPretwuwAVW_query)]), "localSecond" : "c0g14PjpVXH8.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-2.5 * millimeter), 'expression' : "-2.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : -0.5191925843047038, "labelDistance" : -0.004913504235446461 * meter });
                    }
                    {
                        var CIJolqwzpfHzCs_query;
                        CIJolqwzpfHzCs_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomR4C6S4$FACER6R7R8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbSa$SWEPT_FACE",id);
                        var cPgzXqgNThnBlL_query;
                        cPgzXqgNThnBlL_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "ELwctpC3UMWX", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(CIJolqwzpfHzCs_query, cPgzXqgNThnBlL_query)]), "localSecond" : "c0g14PjpVXH8.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-2.5 * millimeter), 'expression' : "-2.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.7314076502356963, "labelDistance" : 0.016343009785193947 * meter });
                    }
                    {
                        skConstraint(sketch, "FV6U53s33f0Z.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "FV6U53s33f0Z.0.visualSharp", "localSecond" : "c0g14PjpVXH8.bottom", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "FV6U53s33f0Z.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "FV6U53s33f0Z.0.visualSharp", "localSecond" : "c0g14PjpVXH8.left", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "h4dr3riNBByO.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "h4dr3riNBByO.0.visualSharp", "localSecond" : "c0g14PjpVXH8.right", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "h4dr3riNBByO.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "h4dr3riNBByO.0.visualSharp", "localSecond" : "c0g14PjpVXH8.bottom", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        var DGQPfSvoaAtwxC_query;
                        DGQPfSvoaAtwxC_query=qCompressed(1.0,"&473$eJx9U9uWmjAU/Zn0pWvpMlFAHhEDgzNcTJiLfXFFCIoIYSAzXr6+wZlap619CATOzj57n5zzbaKB+Rtvjr5GVyDlTf7OU6cRpYXsga9TiECat6xc5es3JnNRTZlkFvTR35H4WHMKhyAknusF1sNyiiMcTHFgL6gJRJOv84rtWktXxBplgFcyl8fu1IQBfPmgI4CnLlZqNnkrRfPxcwxsgq3YCwMVEDVvzim9dIKAl1qQQtjXgdPSULrZgiWlWxVwqe3zhoe1yv7aWTwTpYDe49i+W+Ig9uIF5aAtuEw2HwK8lCaKqCWRDFyymEdxuBJSirLTTDSiE4OMiUlWJCEp4bQHh/0hkKL+T3wEdjyTNwCJMrsKcXE6Ins3vAXqw34KRuHRWA/mjU3t94Fs8jLMsrZu8mp9k5sNX34IxOZ7gk2i2YaqrWPZuMNRA+QtlayRDjHt5KOEJnCEyxbCYo/PjkiKYqmJGh9k85ZyknSXYEXLjkFlNMige1I4uG4bhyW8PfeOdo5f6fqVxFButL7a9DhwitdoLHh18NIn53m71D+pvpe8WXPntI5m1j0yWQb3FlnCizHd9/1CTB5Pr2T6R4YeMvo9NFbLVIupteorr2VXKalMGMDzI+IF8b80EqRfat6DCZD7w+mlMLYxWmyvUUyh0IrAbhIIIkMystR7TBBXKMjPMJjFNyR13tEQOPfF3PY2lb59CGele7aH0CfpwIJK2ujz1ibhdHHlMetnwHH56BRmM5o/icksL5nktqgqnqiZCWtlVAPTR99fENQNJX6JMfk6lBelqp551UpWJTxgpZphAL8IN1VfiDpiUvKmUsQjYIfR7+Nf2me/8c2hDg93XrBim6Uh6okQO86qsyAfExf/BN/xXy8=",id);
                        var CSzXDJvaYpktkr_query;
                        CSzXDJvaYpktkr_query=qCompressed(1.0,"&566$eJx9VNtyozgQ/Rnty1bZhbjaj4AFIQkXCzwT5sUlQNgEg2xQ4thfv4IwmXhnMg9AAae7zzndrX8sDaxfaHfx9TgD2YG2BS2cjjUmtCXxDcqgqHrSZNXuhfCKtSvCiQl9+fc/yeVIY6iAEHuuF5iP2xWKULBCgZ3GS8C6ale15NCPibWYANryil+GKIsA9PESqwCtXCTY7Kues+794wLYGJmJFwbiBzvSbizpFZYMvMKEMYRzHTj5Iu8jR3+Qdr2yPG2Nc9XR8CiqnwaJY6ICxA8ose+2KEi8JI0p6GvK8/07Aa+IcyCdJMKuuNpbhoY1rGMDL2IDVH3MSccdvLTz94pL4GSmFUOe9tyUN3a9NdgRvfHupaA4Hzib0XYSM1nrtZxNDmSgoF31OtktD3ZjOFiLZaxg1dQH1M/6v4rOKHD6OORumZK8cdsabjWc4wLTOBce9DjigYvTdZSEGeOcNbdpMCwm9AwWcwVwdvwbQAUHWvKvELloVRai+nqR7YPyJWoO5wVQw4uxk9adHduvEu+qJizL/thV7e7r7ER5+sFksj5jtMSabYjZcEwbjUCofurEDIruM5ekzCSb7w7L63pwZWrBECOKGBhmwyOG0mfrHZLTfvRfewf8wXRDSNDmk/v1KVow2r55xTfn+/NWn3L929BuR53rLro3H+QlKeHZxFv4IUb3fb9m1uZ6wqv/VZjJ5XymSOISFRRZXMpcDFwz2MOFDAN4foS9IPkjSayoH07PZB3w89v1qTaeEzl9/oxaCJSyvJkxcdexkguUXEyuJl9w+unyQ722vX2rPz+G94076lOkKSnMxtlWp15Z4Sr9pLKcl8BxqXoNy/u4+sas+6ohnNqsbWkuNj08CqkaWG18P8XycJSgpwTh26Pkg6pwtGp7TtqcBqQRJw+AN8yH9WTHiHBOu1YkVoEdRr/Cb7b4vPeXig7f7rwgI/thiy3GDpS0IyEfYRf9PhMiLnQXd7vNq33am6s0G+LsPWlK2ok4AqxHwXnc//8Apzumiw==",id);
                        skConstraint(sketch, "9QInl5iQdtmb", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(DGQPfSvoaAtwxC_query, CSzXDJvaYpktkr_query)]), "localSecond" : "UgPm5EkRB9MK" });
                    }
                    {
                        var gcCjGcJYhNrHNs_query;
                        gcCjGcJYhNrHNs_query=qCompressed(1.0,"&473$eJx9U9uWmjAU/Zn0pWvpMlFAHhEDgzNcTJiLfXFFCIoIYSAzXr6+wZlap619CATOzj57n5zzbaKB+Rtvjr5GVyDlTf7OU6cRpYXsga9TiECat6xc5es3JnNRTZlkFvTR35H4WHMKhyAknusF1sNyiiMcTHFgL6gJRJOv84rtWktXxBplgFcyl8fu1IQBfPmgI4CnLlZqNnkrRfPxcwxsgq3YCwMVEDVvzim9dIKAl1qQQtjXgdPSULrZgiWlWxVwqe3zhoe1yv7aWTwTpYDe49i+W+Ig9uIF5aAtuEw2HwK8lCaKqCWRDFyymEdxuBJSirLTTDSiE4OMiUlWJCEp4bQHh/0hkKL+T3wEdjyTNwCJMrsKcXE6Ins3vAXqw34KRuHRWA/mjU3t94Fs8jLMsrZu8mp9k5sNX34IxOZ7gk2i2YaqrWPZuMNRA+QtlayRDjHt5KOEJnCEyxbCYo/PjkiKYqmJGh9k85ZyknSXYEXLjkFlNMige1I4uG4bhyW8PfeOdo5f6fqVxFButL7a9DhwitdoLHh18NIn53m71D+pvpe8WXPntI5m1j0yWQb3FlnCizHd9/1CTB5Pr2T6R4YeMvo9NFbLVIupteorr2VXKalMGMDzI+IF8b80EqRfat6DCZD7w+mlMLYxWmyvUUyh0IrAbhIIIkMystR7TBBXKMjPMJjFNyR13tEQOPfF3PY2lb59CGele7aH0CfpwIJK2ujz1ibhdHHlMetnwHH56BRmM5o/icksL5nktqgqnqiZCWtlVAPTR99fENQNJX6JMfk6lBelqp551UpWJTxgpZphAL8IN1VfiDpiUvKmUsQjYIfR7+Nf2me/8c2hDg93XrBim6Uh6okQO86qsyAfExf/BN/xXy8=",id);
                        var VVxwGQujfHcwAv_query;
                        VVxwGQujfHcwAv_query=qCompressed(1.0,"&566$eJx9VNtyozgQ/Rnty1bZhbjaj4AFIQkXCzwT5sUlQNgEg2xQ4thfv4IwmXhnMg9AIZ3uPueoW/9YGli/0O7i63EGsgNtC1o4HWtMaEtiDcqgqHrSZNXuhfCKtSvCiQl9+fed5HKkMVRAiD3XC8zH7QpFKFihwE7jJWBdtatacujHxFpMAG15xS9DlEUA+viJVYBWLhJs9lXPWfe+uAA2RmbihYHYYEfajSW9wpKBV5gwhnCuAydf5H3k6A/SrleWp61xrjoaHkX10yBxTFSA+AEl9t0WBYmXpDEFfU15vn8n4BVxDqSTRNgVV3vL0LCGdWzgRWyAqo856XiCl3b+XnEJnMy0YsjTnpvyxq63BjuiN969FBTnA2cz2k5iJmu9lrPJgQwUtKteJ7vlwW4MB2uxjBWsmvqA+ln/V9EZBU4fh9wtU5I3blvDrYZzXGAa58KDHkc8cHG6jpIwY5yz5jYNhsWEnsFirgDOjn8DqOBAS/4VIhdHlYWovl5k+6B8iZrDeQHU8GLspHVnx/arxLuqCcuyP3ZVu/s6O1GefjCZrM8YLbFmG6I3HNNGIxCqzidToDh95pKUmWTz3WF5XQ+uTEcwxIgiBobZ8Imh9Nl6h+S0H/3X3gF/MN0QErT55H59ihaMtm9e8c35/rzVp1z/NrTbUee6i+7NB3lJSng28RZ+iNF936+Ztbme8Op/FWZyOZ8pknhEBUUWjzIXDdcM9nAhwwCeH2EvSP5IEivqh9MzWQf8/HZ9qo3nRE6fP6MWAqUsb3pMvHWs5AIlF5OryRecfrr8UK9tb9/qz4/hfeOO+hRpSgqzsbfV6ayscJV+UlnOS+C4VL2G5X1cfWPWfdUQTm3WtjQXkx4ehVQNrDa+n2J5uErQU4Lw7VXyQVU4WrU9J21OA9KImwfAG+bDeLJjRDinXSsSq8AOo1/hN1N83vtLRYdvd16Qkf0wxRZjB0rakZCPsIt+7wkRF7qLu93m1T7tzVWaDXH2njQl7UQcAdaj4DzO/3/iE6aZ",id);
                        skConstraint(sketch, "ZAPBHnGTBdWI", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(gcCjGcJYhNrHNs_query, VVxwGQujfHcwAv_query)]), "localSecond" : "rY06oKg1H0Lx" });
                    }
                    {
                        skConstraint(sketch, "kZe7EojpHN0f", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "c0g14PjpVXH8.left.end", "localSecond" : "rY06oKg1H0Lx.end" });
                    }
                    {
                        skConstraint(sketch, "9ZcH84tCJzcH", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "UgPm5EkRB9MK.end", "localSecond" : "c0g14PjpVXH8.right.end" });
                    }
                    {
                        skConstraint(sketch, "1439e6dm7soW.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1439e6dm7soW.start", "localSecond" : "rY06oKg1H0Lx.start" });
                    }
                    {
                        skConstraint(sketch, "1439e6dm7soW.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1439e6dm7soW.end", "localSecond" : "UgPm5EkRB9MK.start" });
                    }
                    {
                        skConstraint(sketch, "dymE4ERcvspt", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "c0g14PjpVXH8.bottom.end", "localSecond" : "c0g14PjpVXH8.right.start" });
                    }
                    {
                        skConstraint(sketch, "L9cFNRDUSHjH", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "c0g14PjpVXH8.left.start", "localSecond" : "c0g14PjpVXH8.bottom.start" });
                    }
                    {
                        var tiMActzYNosNXy_query;
                        tiMActzYNosNXy_query=qCompressed(1.0,"&652$eJx9VF13qjoQ/TO5L3ctXSZ8ySNisNQiGLAt58UVICilEIW0fvz6E6jH0/bW+5ClJDOTvffsyT8TDSzfWHPy9DABySurM5Y5Da8saI88Te5lrCneL3uo2yOw/9VDiEBWtLRKis0bFQWvp1RQC3rovyfRacdCqACfuDN3YT2spzjAiyle2HFoAt4Um6Kmr62l95dSwGpRiFOXNaEAXz9CFeDpDEtU26IVvPnYHAObYCty/YU84DvW9Fe62QQBN7NgCOFQB04b+mKWxzStZnUJ19qhaJi/k7fvO/p9oQyEcxzZd2u8iNwoDhloSybS7QcANwtTWaglgVjMSLwMIj/hQvCqF0UnBhkTk1CSkowwkocDqA4VIPjuf85V8MpycSMglWQTH5fnE7JflVtBQzjMgOqfjM1o2dih/T4STVH5ed7umqLe3KxNledfHNHlgWCT6PZYautYNu7iQgMUbShoIyJC7YuEJnD4jMbcoqsnh6dludb4Dh9F85YxknVNsIJ1V0HeaJDOPUYIR5/t49CUtX889BXXn0sMyUYbyj+DHDjlPhhzVh/d7NF5elnrl1L/VqzZMOe8Ce6tOTJpDg8WWcMrMd3zvJJPVuc9mX67YYDGwwEy5aJyJXKlQ8m16pQSkoQBXC8g7iL6CSNBxlXzAcyAOBzPz6XxEqH45XNUIqNQSlA3CUQhKtEsRJBJUC6jYN6HoVF0A1LHHclWzMul7W5r/eXBv69mPT2kXIrCfjjVS9cm/jT+xDEfSulmTD37+X1YPPLJfVFRwWxe1yyVM+PvJFENTFeeFxOlG0r8HGHydSivSKWeRd0KWqdsQSs5wwB+AU6lL/guoEKwppaFVWD7wd/0L/Y5bD1T0eHxzl0kdLs2+G7C+SujdQ/Iw2SGe8U/K3fDJ5090nHaBo4+H21axdyvr80Bx/nLr/m8eOYRwz8g6eVNrEkIRdwKC63sskuWr074hIOo9/B336hjac2BikByRWwC6RNMQmxHf19Otxb84nBkoVssiJpdwY72I8rPpNhODO3aWr3TgOjwmoJGjkzT1Ougdc+g7F4OIrLCPzXui/L+bHy3Wb3b+601jZNOeXtLq5w1Pe3Jg0z+oK3pval08IhJhJ+/CacpwFHKqTm1A+7E7I5qvXDppcJHzm/pS+1j",id);
                        skConstraint(sketch, "qzStzNLhagMv", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([tiMActzYNosNXy_query]), "localSecond" : "UgPm5EkRB9MK.start" });
                    }
                    {
                        var uLpWwwgUnCmPgI_query;
                        uLpWwwgUnCmPgI_query=qCompressed(1.0,"&652$eJx9VF13qjoQ/TO5L3ctXSZ8ySNisNQiGLAt58UVICilEIW0fvz6E6jH0/bW+5ClJDOTvffsyT8TDSzfWHPy9DABySurM5Y5Da8saI88Te5lrCneL3uo2yOw/9VDiEBWtLRKis0bFQWvp1RQC3rovyfRacdCqACfuDN3YT2spzjAiyle2HFoAt4Um6Kmr62l95dSwGpRiFOXNaEAXz9CFeDpDEtU26IVvPnYHAObYCty/YU84DvW9Fe62QQBN7NgCOFQB04b+mKWxzStZnUJ19qhaJi/k7fvO/p9oQyEcxzZd2u8iNwoDhloSybS7QcANwtTWaglgVjMSLwMIj/hQvCqF0UnBhkTk1CSkowwkocDqA4VIPjuf85V8MpycSMglWQTH5fnE7JflVtBQzjMgOqfjM1o2dih/T4STVH5ed7umqLe3KxNledfHNHlgWCT6PZYautYNu7iQgMUbShoIyJC7YuEJnD4jMbcoqsnh6dludb4Dh9F85YxknVNsIJ1V0HeaJDOPUYIR5/t49CUtX889BXXn0sMyUYbyj+DHDjlPhhzVh/d7NF5elnrl1L/VqzZMOe8Ce6tOTJpDg8WWcMrMd3zvJJPVuc9mX67YYDGwwEy5aJyJXKlQ8m16pQSkoQBXC8g7iL6CSNBxlXzAcyAOBzPz6XxEqH45XNUIqNQSlA3CUQhKtEsRJBJUC6jYN6HoVF0A1LHHclWzMul7W5r/eXBv69mPT2kXIrCfjjVS9cm/jT+xDEfSulmTD37+X1YPPLJfVFRwWxe1yyVM+PvJFENTFeeFxOlG0r8HGHydSivSKWeRd0KWqdsQSs5wwB+AU6lL/guoEKwppaFVWD7wd/0L/Y5bD1T0eHxzl0kdLs2+G7C+SujdQ/Iw2SGe8U/K3fDJ5090nHaBo4+H21axdyvr80Bx/nLr/m8eOYRwz8g6eVNrEkIRdwKC63sskuWr074hIOo9/B336hjac2BikByRWwC6RNMQmxHf19Otxb84nBkoVssiJpdwY72I8rPpNhODO3aWr3TgOjwmtL7hWjqddC6Z1B2LwcRWeGfGvdFeX82vtus3u391prGSae8vaVVzpqe9uRBJn/Q1vTeVDp4xCTCz9+E0xTgKOXUnNoBd2J2R7VeuPRS4SPnN/KJ7XE=",id);
                        skConstraint(sketch, "8rm5VzLf4Hkq", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([uLpWwwgUnCmPgI_query]), "localSecond" : "rY06oKg1H0Lx.start" });
                    }
                    skSetInitialGuess(sketch, initialGuessF2TZRrDa23lii9e_7);
                    skSolve(sketch);
                }
            };
        try(features.F2TZRrDa23lii9e_7(id));
        features.FDYBg1NaLDRhsY7_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var fwmxEyifssgPqK_query;
                    fwmxEyifssgPqK_query = qSketchRegion(id + "F2TZRrDa23lii9e_7", true);
                    var UTFWcHoYMqiVMw_query;
                    UTFWcHoYMqiVMw_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMgLy6MXmZjgBckNkBePbAmipl6QRYjz6ytIJiHT6Yu2Kx2d79wfngPWJy6HeEpKwLgUL5yFsq39cTzBY9fUs4PHl5FQwBsl1JAPHfcoQJ8bYgMULJAWeBK9auX74Qz4GLl5lCa60HZcUiXaJmKeCSLmQgKhMTWg4Rh6MQHh8zGbtbx5jdhDuPldTD68/Ky5PPAwna+WJ1FCvhkeH4difBaSpx2Zg+PF/PU/Bsg9yv27AiV5lO8IB/0zV9XTu8+IkQo4PfNWQyWc+/gFQ2xiC9vY8WfazWhujKgxKo1RZYyYMQWi7qRoFJ6RKYjiDEdJ/pXF12M8xTM8x1SrW4s7N7Gt/Lgu5c0Fri/sCTQBEz2tS3E4XYMIqKIujM1/K1caaIEUR4socVdFgDKUBCjxdxq4leIgGvqnd01cYWhi6Fu6AV4a7P6Do/Odg/A8sZp0W222590aLYpx26FXJU9M29OdJRuU5cVVBDoXW7r3UJPaGgRWN8J7Yw/CBbff0v2SiIfWW4qaKu63TcMr3fu003oOCH7FsZaaXDjQNkf4O8enqo5NNL2iTcUTWmtsAG8ISm287TKqFJeN1rWBn2a7v95a2AQ=",id);
                    annotation { "Feature Name" : "Extrude 12" }
                    extrude(context, id + "FDYBg1NaLDRhsY7_7", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([fwmxEyifssgPqK_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([UTFWcHoYMqiVMw_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FDYBg1NaLDRhsY7_7(id));
        features.FCrhYq2WmcEUzMG_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CmRNCSeDzVrvYk_query;
                    CmRNCSeDzVrvYk_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F2TZRrDa23lii9e_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$c0g14PjpVXH8bottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FDYBg1NaLDRhsY7_7opExtrudeRbSa$SWEPT_EDGE",id);
                    var xKVJoUfguJAKty_query;
                    xKVJoUfguJAKty_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F2TZRrDa23lii9e_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$c0g14PjpVXH8bottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FDYBg1NaLDRhsY7_7opExtrudeRbSa$SWEPT_EDGE",id);
                    var FZDEiImUjDJrIs_query;
                    FZDEiImUjDJrIs_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F2TZRrDa23lii9e_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$c0g14PjpVXH8rightC0M5R4R5R6R7R8RaRbRcRdSc$UgPm5EkRB9MKR4R5R6R7R8CbA1S11.9$FDYBg1NaLDRhsY7_7opExtrudeRbSa$SWEPT_EDGE",id);
                    var tfEtZcQmvCQuGl_query;
                    tfEtZcQmvCQuGl_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F2TZRrDa23lii9e_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$c0g14PjpVXH8leftC0M5R4R5R6R7R8RaRbRcRdSc$rY06oKg1H0LxR4R5R6R7R8CbA1S11.9$FDYBg1NaLDRhsY7_7opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 14" }
                    fillet(context, id + "FCrhYq2WmcEUzMG_7", { "filletType" : FilletType.EDGE, "entities" : qUnion([CmRNCSeDzVrvYk_query, xKVJoUfguJAKty_query, FZDEiImUjDJrIs_query, tfEtZcQmvCQuGl_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FCrhYq2WmcEUzMG_7(id));
        features.FzUQXWBrw81xDzc_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var OigiIFfPrlaYHZ_query;
                    OigiIFfPrlaYHZ_query=qCompressed(1.0,"&2dc$eJxtUdt24iAU/RnmsV0lMYl5zAWcrGi0kK6OvmSRgEqrwRK0tV8/JNpOOzNvsOHs2/kRe+D+KPR55tEacKHlSXCs1T5ykruZb7F6J1p+xaDFPAodwGXH9rXcHJmRqk2ZYRGcOf++lOeDoNAFc5JNsiKaVilaoCJFRbKkIVBabmTLdt0g5lEGRGukOfdTMQPo80JHAKUTZN1sZWeUvoBjkBAUldm8sA/qIPQgmfHYARmPIIXw1ge4GTfdAvv53aZzw5cqeJVazA9W/aWPPRBxQHNUJj8rVJRZuaQCdM/CNNuLgYzTBpzO73iGc3wfNqveK/FJQMYkJIw0hBNB1vbTW/60ynP5S5UC/fmQXL2EANdRTKFZdiZyHpLnKlAH9Gb0kQvCbXj6iBZldQ16rT1rjbrUTpy+YuKSEfEiSKBL/GRsi8FRgq5O4PgLz4D/z0TzlHkP9emVUnd9WvQmki3br4UehuOp3c9got//d9HvwT8ob9YAO+WK6JQ57k7KUFTBZyVw5IbC5/ugU48fozQAsqOGaYO/sMAA4HQZb2DBpinZdsugp+mXHC0GP38p3zjebWDz1ErtBGvVIb4c7IwHZohM0G/SdeaF",id);
                    annotation { "Feature Name" : "Chamfer 20" }
                    chamfer(context, id + "FzUQXWBrw81xDzc_7", { "entities" : qUnion([OigiIFfPrlaYHZ_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(0.91 * millimeter), 'expression' : "0.91 mm" }.value, "width1" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FzUQXWBrw81xDzc_7(id));
        features.FZTnukwXiRkleKq_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var HBAbjUYBvSKwFK_query;
                    HBAbjUYBvSKwFK_query=qCompressed(1.0,"&408$eJx9Ult3ojAQ/jPZRz0kyO2RS2g5qKUJbrUvngAR06qxkFrtr9+Attt2232DmW9mvkt+BRa4febNaWLTAhQbvqt4FTdy68PQmFi6VvFGHC41pGs2MS49iEAlWrYtRP3MlJC7iCnmwwn6t5Of9pxCE9yQ5CqZ+uNlhDM8jfA0XFAPyEbUYsc2bX/AogzwnRLq1E0FDOD3HzoCOLrCmtVatEo256ILQoL9PLmZ6obc86Y/mVQBAknlQwrh0AZx6ZZtFtupUbem97R0XkTDb/b6+lMnv19UAZriPLxe4mme5AvKQfvIVbk+E0gqWoLD6TWexGl865X3HVdiE4e4xCOMlKQinKw06Jg+3KepmMuc47+A8MLFA3HhBxSqRat8NAsfl47c46NqnitOKi2e3uEsX16EXiJJdkqebSeos5iYZEQsHxJoEjt0tTGxH+ILE+h+2NPXvyNRPiTWrDi8UGquDllHIlyz7Yo3/XAw1vn0JPrMPx39LPxt5WAFYpTfkyZiyNwI4fGl824JHJket6ut08q7t1HqANFSxRoVf9gCHRBHi6CGUzaOyLpdON2aLmQ/6/l8uTxA1tDRegopN5zt5D44f+gZC0ww0QOw7Dl/VmF/iQ95b2T1aymNGo6yh/3v+bVbSKXk9if0AJXDEdjwlfofwgL6ia9/hJRgVmdbCz+SwJukP6OahWHLtIbXxvhIUKFByOhRaKUtJCZ8N+r71AeQg/h1dju/C5oXFx6j17LPCNl/AC3iPfU=",id);
                    annotation { "Feature Name" : "Chamfer 21" }
                    chamfer(context, id + "FZTnukwXiRkleKq_7", { "entities" : qUnion([HBAbjUYBvSKwFK_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.91 * millimeter), 'expression' : "0.91 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FZTnukwXiRkleKq_7(id));
        features.FxMBlV2CSjtle4z_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ELBbUCVFtwVyMp_query;
                    ELBbUCVFtwVyMp_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F2TZRrDa23lii9e_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$c0g14PjpVXH8leftR4R5R6R7S7$isStartFR8CbA1S11.9$FDYBg1NaLDRhsY7_7opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 19" }
                    chamfer(context, id + "FxMBlV2CSjtle4z_7", { "entities" : qUnion([ELBbUCVFtwVyMp_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FxMBlV2CSjtle4z_7(id));
        features.FNPQ8loFweyUaa4_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VsceNHlwKIdSOD_query;
                    VsceNHlwKIdSOD_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Plane 2" }
                    cPlane(context, id + "FNPQ8loFweyUaa4_7", { "entities" : qUnion([VsceNHlwKIdSOD_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(31 * millimeter), 'expression' : "31 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FNPQ8loFweyUaa4_7(id));
        features.FCu1MaHrx0i3Ip9_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFCu1MaHrx0i3Ip9_7 = { "jBPUL3EO1Rpa" : [0.0, 0.012] };
                    {
                    }
                    var PQiGOhivzhXYDY_query;
                    PQiGOhivzhXYDY_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FNPQ8loFweyUaa4_7planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 14" }
                    var sketch = newSketch(context, id + "FCu1MaHrx0i3Ip9_7", { "sketchPlane" : qUnion([PQiGOhivzhXYDY_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skPoint(sketch, "jBPUL3EO1Rpa", { "construction" : false, "index" : "0" });
                    {
                        var BQFCdonvvKnuJu_query;
                        BQFCdonvvKnuJu_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "jBPUL3EO1Rpa.positionSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "jBPUL3EO1Rpa", "externalSecond" : qUnion([BQFCdonvvKnuJu_query]) });
                    }
                    {
                        var HWFSqkpUtwwISP_query;
                        HWFSqkpUtwwISP_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "rzPhYG8TCr1p", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([HWFSqkpUtwwISP_query]), "localSecond" : "jBPUL3EO1Rpa", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(12 * millimeter), 'expression' : "12 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "labelRatio" : 0.2879739065215752, "labelDistance" : -0.03809710964560509 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFCu1MaHrx0i3Ip9_7);
                    skSolve(sketch);
                }
            };
        try(features.FCu1MaHrx0i3Ip9_7(id));
        features.FXmv0s8YxthsdIq_7 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                        features.FHivUh5g8VdHMAb = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var iQbbkBraDUFunB_query;
                                    iQbbkBraDUFunB_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCu1MaHrx0i3Ip9_7wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$jBPUL3EO1Rpa",id);
                                    annotation { "Feature Name" : "Mate connector" }
                                    mateConnector(context, id + "FHivUh5g8VdHMAb", { "originType" : OriginCreationType.ON_ENTITY, "originQuery" : qUnion([iQbbkBraDUFunB_query]), "entityInferenceType" : EntityInferenceType.POINT, "secondaryOriginQuery" : qUnion([]), "originAdditionalQuery" : qUnion([]), "realign" : false, "primaryAxisQuery" : qUnion([]), "secondaryAxisQuery" : qUnion([]), "transform" : true, "translationX" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationY" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationZ" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "rotationType" : RotationType.ABOUT_Z, "rotation" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "allowOwnerEntity" : false, "requireOwnerPart" : false, "ownerPart" : qUnion([]), "specifyNormal" : false, "nx" : { 'value' : try(0), 'expression' : "0" }.value, "ny" : { 'value' : try(0), 'expression' : "0" }.value, "nz" : { 'value' : try(0), 'expression' : "0" }.value, "flipPrimary" : false, "secondaryAxisType" : MateConnectorAxisType.MINUS_X, "isForSubFeature" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.FHivUh5g8VdHMAb(id));
                    }
                    var qgGTvawGifIzqO_query;
                    qgGTvawGifIzqO_query = qUnion([ qEverything(EntityType.BODY)]);
                    var PtEOIgktFUCpNt_query;
                    PtEOIgktFUCpNt_query = qBodyType(qCreatedBy(id + "FHivUh5g8VdHMAb", EntityType.BODY), BodyType.MATE_CONNECTOR);
                    annotation { "Feature Name" : "Derived 3" }
                    importDerived(context, id + "FXmv0s8YxthsdIq_7", { "newUI" : true, "partStudio" : { "buildFunction" : e91f9fc8f1f903dd7f964b35e::m7b95530c55821adf07c933c8::build, "configuration" : {}, "partQuery" : qUnion([qgGTvawGifIzqO_query]) } as PartStudioData, "location" : qUnion([PtEOIgktFUCpNt_query]), "placement" : DerivedPlacementType.AT_ORIGIN, "mateConnectorIndex" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "mateConnectorId" : { 'value' : try(0), 'expression' : "0" }.value, "mateConnectorIndexInFeature" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "includeMateConnectors" : true, "parts" : qUnion([]), "buildFunction" : function()
                                {
                                }, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FXmv0s8YxthsdIq_7(id));
        features.FjV8823O695iLtL_14 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var iionEkVznooPBn_query;
                    iionEkVznooPBn_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1A8HHkEZWxBk3iWE9MAqmGqqEQxvrvG2Sml870uPvtfq+XKIBdJ5vHJqCuB6Vq+VWoU8eN0reEGx66G+8vwh61pO4YMpIuUxy+5QnaIpwgHB/pHHSjTurGL23ox44l5iBvRplH/xVxQL8D9QElS0QFnFVrdDMsZxATFLI0wxbQtWyekmkZeZCWoUtddzSBhVrW2NvuwgN/18U+d+6qkVlt1b/6OE+iEugasXiVI8xSdqQS2k9pivNgIC1pYYn2d6cLM6daLTQX2hh97T0TnwRkQqZkRjgRpCAlfXW90RiMrv/BfbjID/PPQQC2m7Mhfjyx4aMsOQ5HsRiCzWExvVcYVxhxUbH9Ond0jb5N05WSCNskPaAty/vHH9jVjt0=",id);
                    var haqQdIoSKHYnas_query;
                    haqQdIoSKHYnas_query=qCompressed(1.0,"&3b7$eJyVUtuSojAU/Jnsy1ZJGRCERy5BmBHQBFedFypCxIxyGcAL8/Ubna0Zd7e2an0JCUn36T6nv1kqmB9Z0wdjsgEZa/iJZW5TFfYw0PDQ1MRXxcPrSihgZce7Pu5rZlGAPg9kBJAzQYJgx9uuaj5+6sDGyIz9KBQXVc0a2vGq9DNLBn5mQgKhNJagpEpiowEXo9fL094b5vAi/3hJ4C8t3wvW5MxdbY9vT77qnN3yOC0TeOYNi2pigLer+Fu9DJBnFNtegsLYj9eEgXbPunT3odPPSCpB0JClfr4c7Pmpy4YYYhkreIRVWxeCBoY0oNJgIw1SaZBJY8CLuuFlh3UyBn4ww34Yf7XjC4zHWMcGpqLAAI7AdlG4q2eqYOM1v3vExKPtf8BP+9h61/p2Yl1Wj8GByqdIdDFYKL3xIHTn9f55qdh6bocPQqchdU37oLi6mf4JJVAGGW9pseH58TZ/h3bUhIH8981tiFABEfYnfmhOEwfNUOig0F6LOVcNz3lJD62pYVFGxlCo0THcYMgwtBWRQSty1v8Yp4iYAdx5FoZq4PeLrF25kwRWNWan6nASUkW4yRLN4uRGIsOrRBF/KFyPrqb0O+KttAWuNt97b0R/8SZOq3kF7ZhdlSVLRfyjWvCpwFkEgaCSr57QKkb4d0+frKKFvGw7WqYspIVoAYB3DjZCeFXPaNexphS8I2BHs/VPSzYfmg==",id);
                    var XdwOLkhwKpTTmV_query;
                    XdwOLkhwKpTTmV_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMgLy6MXmZjgBckNkBePbAmipl6QRYjz6ytIJiHT6Yu2Kx2d79wfngPWJy6HeEpKwLgUL5yFsq39cTzBY9fUs4PHl5FQwBsl1JAPHfcoQJ8bYgMULJAWeBK9auX74Qz4GLl5lCa60HZcUiXaJmKeCSLmQgKhMTWg4Rh6MQHh8zGbtbx5jdhDuPldTD68/Ky5PPAwna+WJ1FCvhkeH4difBaSpx2Zg+PF/PU/Bsg9yv27AiV5lO8IB/0zV9XTu8+IkQo4PfNWQyWc+/gFQ2xiC9vY8WfazWhujKgxKo1RZYyYMQWi7qRoFJ6RKYjiDEdJ/pXF12M8xTM8x1SrW4s7N7Gt/Lgu5c0Fri/sCTQBEz2tS3E4XYMIqKIujM1/K1caaIEUR4socVdFgDKUBCjxdxq4leIgGvqnd01cYWhi6Fu6AV4a7P6Do/Odg/A8sZp0W222590aLYpx26FXJU9M29OdJRuU5cVVBDoXW7r3UJPaGgRWN8J7Yw/CBbff0v2SiIfWW4qaKu63TcMr3fu003oOCH7FsZaaXDjQNkf4O8enqo5NNL2iTcUTWmtsAG8ISm287TKqFJeN1rWBn2a7v95a2AQ=",id);
                    var zprsFLTQIPQgtt_query;
                    zprsFLTQIPQgtt_query=qCompressed(1.0,"&32c$eJyVUl1vmzAU/TN3L5NAmEAgjwScBHVAatOu7AUZcIK3gik4abNfPyed2kzVNO3FX0f3+Jxz76elC7cHPp4Sj1bQ8FEcebMaZRdayZxYgaN3l1jnlTLgvRLqlJ8GvmSA3y7UARytsSZoxaTk+ProQ0hwkMdZqgE58JEpIfu4WdoQNwGiCJmeiUzX1Ic5rB66ozX5xYtqpyZ+Kr3fWj53fNzzVe6J6UTmm++ZfRi3pfUsRp4NdAFPZ/GX/xqgNzgPNyVO8zgvKIfpB1d1+6ozbmitv2nXmfz5vLy1v0mvkkrJjiBikxlxiBv6WpWxMA1mGpVp1KbRmB6IbhhFr4hPPYiTLYnT/D2T92LiEZ8sCKMGmpkzUHK4wrjGdv+scuCR79R/l7kwin37oY4iGxoxsa4S+8Ml+ogpFqDE/ohc8kMzyEi8jtPgSxnhLU4jnIaFjlhqftGzxylwSE2QTZCW4hMUznTjl1lU/CU+3dcFrPw6De5t75AV2c0UlpYc8IsaD40WqSeKfsXbvLyQoOosTs8c0mads53rvuzMHaw24njXunv/vtkkQdUxxUPZ97zWM5cNms+F6C5JNFV9doMfckz+dPPGSmsQ/aRYX/OUddo8oCsHlRYuhy1Tio+95nUgzLbFL3Il+Kg=",id);
                    annotation { "Feature Name" : "Transform 1" }
                    transform(context, id + "FjV8823O695iLtL_14", { "entities" : qUnion([iionEkVznooPBn_query, haqQdIoSKHYnas_query, XdwOLkhwKpTTmV_query, zprsFLTQIPQgtt_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(-1 * millimeter), 'expression' : "-1 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FjV8823O695iLtL_14(id));
        features.F6lQ2pIKHHBilZL_14 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var QQkZQdDcIpOSXk_query;
                    QQkZQdDcIpOSXk_query=qCompressed(1.0,"&721$eJyNlF13qjoQhv9Mzs1ZS5cJH8oln5ZaBANW6Y0rQlBEiIXsrfXX70Ctte72rHORpSSTmXeezMw/hgJmv2j95qnhGqz3tEpp6tSs1KE58BSxl9I6/33ZQ2JPxYP3Mwy7749fNYQIpHlDynW++UV4ziqLcKJDD/19Er0daAgl4GN37E71p5VlB/bUsqdmHGqA1fkmr8i+0dVOBAG04jl/a28ZBNjXj1AGtjW2hcpt3nBWv2+OgIltPXL9qThgB1p3Id3UQMBNdRhC2FeB04Q+H2cxScpxVcCVcsxr6h9E9NcWR+coBeHEjsyHlT2N3CgOKWgKypPtuwA3DRPhqMEBn45xPAsif804Z2UHRcVDPMIaJjjBKaY4C3tQ7kuAs8N/nMtgTzP+g0Eikl37dnF+Q+Ze+smoD/spkP234WYwq83Q/D3gdV76WdYc6rza/OibSMsXhsjsiG0Nq+ZIsHV0027twiHIm5CTmkeYmBeEGnDYmMRMJ/OFw5KiWCnsYJ94/SulOG0fQQ9WrQcRcYjbihmGcHBbTg5JaPNRQ191fQQZimyUvvjTy4BTvAYjRquTmz47i91Kvbj6t6T1hjrnTfCoT5BGMnjU8QpeE1M9zyuYMT+/YusuQg+N+j2kiUXEWouV9EWuZUuKiySGwPUC7E6j7zRiNLwy78EU8OPpvCyGuwjFu1urtbBCCUZtJ2AJy1jREUYaRpmwgllnhgbRD5La3JF4ikkxM91tpe6e/Mdy3KWHpItT2DWkfHk1w7fimxyzvkA3pvLZzx7D/JkZj3lJODVZVdFE9Ix/EIkqwJp7XoyltintZWTjr015VSp45lXDSZXQKSlFDwP4RTgRdcEOAeGc1pVwLAPTDz6vfymf49bTJBWeHtzpmmxXQ3YwGNtTUnWCPBuP7Y74Lbkf6qQtj2SUNIGjTgabRtJeV9fHAafJ7mUyyZcsovY3Sjq8a90IIY8brqO5WbSXxdQJF3YQdTV8XzfySJRmT0ZgfVWsAVEnNg5tM/qcpG7FmQ6xov4tWQCQCkuzzIA5MX0gSgvA3JIyo3UX3XgS8FftfOum7v+kgKIXXFsESfs81+gNBShLGlXTctiwxfUqGjh3IKzY2MApebLwtomHHYj3Vm6F3GNQVAFh3YEQcWSClfSi7Uu13/WNKl/7RgHJYAPlYHd4Xj6MxNjf3g+/T2Mw3wSlYhfY0LzJN+84Ao5Zb+NXtCgTe372xi1QJ9/vKb/h+c1rtqkrA+Cc57PlwqiPI3iyzkmHToV/AEHwKV0=",id);
                    var xNfQiYdcBdpMlT_query;
                    xNfQiYdcBdpMlT_query=qCompressed(1.0,"&71e$eJyNlF13qjoQhv9Mzs1ZSxcJX3KJfFhqEQxYpTeuCEFRIRbSrfXX70Ct23bXs85FlpJMZt55Zib/DFUwfaP1u69FK7Da0yqjmVuz0oSW5KtiL6N18euyh8SehqWPMwy7789fLYIIZEVDylWxfiO8YJVNODGhj/4+id8PNIIyCLA38ibm09J2QmdiOxMriQzA6mJdVGTfmFonggBa8YK/t7eGBDjXj0gBjj1yhMpN0XBWf2wOgIUdM/aCiThgB1p3Ib1siICXmTCCsK8Bt4kCPsoTkpajageX6rGoaXAQ0V9bHJ2jDERjJ7Yels4k9uIkoqDZUZ5uPgR4WZQKRw0O+WSEk2kYByvGOSs7KBrW8QAbmOAUZ5jiPOpBpS8Dzg7/ca6APc35HYNUJLsKnN35HVl7+Z5RH/YzoATv+lqa1lZk/ZJ4XZRBnjeHuqjWd30TefHCEJkesWNgzRoItq5pOa1dpIOiiTipeYyJdUFoAJeNSMJMMpu7LN3tlio7OCdev2UUZ20RzHDZehARddx2jB5B6badXJLS5rOHvur6DKKLbNS++NPLgbt7DQeMVicve3bn26V2cfVvSes1dc/r8NEcI4Pk8GjiJbwmpvm+v2PD2fkV298i9NCg30OGWESslVhpX+RatqS4SEIHnh9ibxL/pBEj/cq8BzPAj6fzYqdvY5Rsb61WwgqlGLWTgGWsYNVEGBkY5cIK5p0ZkuI7ktrckSjFeDe1vE2lbZ+Cx3LUpYfki1PYDaRyqdowsJObHPO+QDeiyjnIH6PimQ0fi5JwarGqoqmYmeAgElWBPfP9BMvtUDqL2MFfh/KqVPAsqoaTKqUTUooZBvCLcCL6gh1CwjmtK+FYAVYQ/rn+pX2OG9+QNXh68CYrslnq7DBkbE9J1QnyHTxyOuK35O70Sdse6SBtQlcbS+tGNl6X1+KA03j7Mh4XCxZT5wclHd6VOYwgTxpuopm1ay+LVyeaO2Hc9fD3vlEGojV7CgKrq2IDiD5xcORY8Z+X1Ks4MyFWtb8lCwDyzjZsK2RuQh+I2gKwNqTMad1FHz4J+Mv2fete3f9JAcUvuLYJkvdFYdAbClCRDaplpd6w+fUqktxvIOxkuIYT8mTjTZPoHYiPUW6FfMegagLCqgMh4igEq9lF25du/zY3mnIzNwZIpTVUwu3hefEwuGsJ6kTS2HgNH6Sn0w9FHADXqjfJK5qXqTM7+6OWplvs95TfwPyhlG3eqgTc82y6mA/r4wCe7HPacdPgb0odJ50=",id);
                    var HrIqBSTCDdwAqj_query;
                    HrIqBSTCDdwAqj_query=qCompressed(1.0,"&78f$eJyNVV1zqjoU/TO5L3dGx4QveeTTUotgwNPSFydAUKoQCznV+utvQOuxH565D4yS7Oy91tprh39MBcx/0+bdV6MUpFta5zR3G1YZ0Br5iljLaVO+ndeQWFPx6LSHYf/+8atGEIG8bEmVlqvfhJestgknBvTR9534fUcjKIEAexNvZjwsbSd0ZrYzs5JIB6wpV2VNtq2h9iAIoDUv+Xt3yiTAubxEMnDsiSNQrsuWs+a0OAYWdozYC2Zig+1o05f0chMBLzdgBOFQBW4bBXxSJCSrJvUGLpV92dBgJ6q/dnL0iXIQTZ3Yuls6s9iLk4iCdkN5tj4B8PIoE4laHPLZBCfzMA5SxjmrelFUrOEx1jHBGc4xxUU0gPJQApzt/rIvgy0t+I2ATJBNA2dzfEfWVroVNITDHMjBu7YazRsrst5GvCmroCjaXVPWq5u5ifT0zBCZ77GjY9UaC21dw3K6uEgDZRtx0vAYE+ssoQ5cNiEJM8ji0WXZZrNU2M458OZ3TnHeNcEIl10GUVHDnWO0CI6u7eSSjLYfHvqM66OIJtgoQ/FnUAB38xqOGa0PXv7LfXxZqudU/1a0WVH3uArvjSnSSQH3Bl7CCzHV9/0NMxfHV2x/qTBA4+EA6eIh4knFkw0F16pTigsSGvD8EHuz+CeMGGkXzQcwB3x/OD5ttJcYJS/XUamIQhlG3SRgCctYMRBGOkaFiIJFH4ZG8Q1IHXckWjHdzC1vXasvD8F9NenpIemcFPYDKZ+7ZgZ2csWxGArpJlQ+BsV9VP5i5n1ZEU4tVtc0EzMT7ARRBdgL30+w1A2l8xQ7+PNQXpAKPcu65aTO6IxUYoYB/AScCF+wXUg4p00tEsvACsI/xz/ZZ7/2dUmFhztvlpL1UmM7k7EtJXUPyHfwxOkVv1buhk86e2TjrA1ddTpatZL+urw0BxymL8/TafnEYur8gKSXNzXMCPKk5QZaWJvusLh1okcnjHsPf/WNPBbWHMgIpBfEOhA+cXDkWPGfm9SrOTMgVtTvkIUA0sbWbStkbkLviNIJYK1JVdCmr24+CPGX3f3W37r/UwUUP+PGJkjalqVOr1SAsqRTNa+0lj1ejqKR+0UIOzFXcEYebLxuE60X4jTKHZCvMiiqECHthRB1ZIKV/Mu3ARnoFmos5xdwo9cRYUdcrk1NuRi654w19TNarMjimJoJrxYgxgvnJ5tekVJGwA0m47vV4s16XRt2kp67e9L3fEP91WVYlS9IF6uwUpwNNnV/elUOq92YK8r1kjY6ifK9Tx2m42L+9Gg2+zE82Mesb5QK/wMADUXB",id);
                    var DaxGSCXquHGQvt_query;
                    DaxGSCXquHGQvt_query=qCompressed(1.0,"&24c$eJx1kV9TqzAQxb9M7uO901Ap5TGEpDJYWjd0xvrChBBL1EILabV+evlTHWec+5jdPXt+e/IncNH9STeX5UzkKH/VVaEL3tR7gumkq2EHFaaV+9zsTtKaugqllQQvnd+d9HLQAk/RCqJFlJC7LGRrloQsoVvho7oxO1PJ13ZY7AqJdGWNvfSqQCL2/RA3iIUL1tGUprV1MxbniAIjabRKukZ90M1gGRWBg6KCYIHxvxniaq7aNZ/Fk1079Y+Z92YavTp07sf+xGFRgUTMUnqbsSSN0q3QqH3RVpUjQFQIhSbHiaw/wJSB54ILM/BgLjxkWmFlYzn4VI2OPuI5CQS229YSZ0NfMq8+sHfbnAoNqmcm6+x6zDXaqLL1mADgPkZwYAo3xBkqVy/wIQcFBegO5nz54Ese83tfPf536D1+foxj81CnmoFLvS5DTigb537QqufI3eTnNyGmT+d1T0tLuX/STUcrUXDXfVc2CL9NvsR/sUZ8tZjf7jZneixJuM0z74eqv/ITnBG7hA==",id);
                    var aCfAYhibucUfFX_query;
                    aCfAYhibucUfFX_query=qCompressed(1.0,"&304$eJx1Ul1zojAU/TPZx+0QLKCPAYNlqGhvYHbtCwMkSloVDdHW/voNaFs72z5lcpNzz8e9v3wHPRyEOk1dVqJyLbZc8FA1G4IDa+qC1Z8Owzbisi02pVwdCi2b7bjQBcFT+/+X9LQTDA/QDKJJlJD7fEznNBnTJFiwEWqUXMltsW6J3TcukNhqqU8dyi8Q/biwW0THE2pU1bLVjToXhygAStJolpiHZidUTxlx30YRJ5hhfOOisBpW7Tx0Y2vVDkb73HuRSsx2hn3fWe0bccRimgZ3OU3SKF0wgdpnoav6LCDirELH01s4DePwYVQ9dlrBARc8GMIISqiAgzCfXuOnxziWf5tU0M8PQXXWMkJhSXyG9aLVxM6C59xrdvRVqwMXUBnz7A+dp/nF6CX+aKubc+yAu4jBhgHcEgzYAifwTDAhCehFCfau+vT170RUT5GTlccXxgbL47wTEdTFZilUD/bvzXx6EYDLD2b7k/lH99beKpo3kLXvOWYXSsSFkscvG2QsgF2+o5mHZMt0oXT4Lt6MlMzP7DZbohQyerUyBoiXX/38xhyFs8nwbpUdg31Nxosy966MfJ9CjwKOVbqv1plOBrrpUGA7/wD1Y/AV",id);
                    var ByhvepFPlEzqWw_query;
                    ByhvepFPlEzqWw_query=qCompressed(1.0,"&78f$eJyNVV1zqjoU/TO5L3dGh4QveeTTUqtgwNPSFydAUKoQCznV+utvQOuxH565D4yS7Oy91tprh38sFcx/0+Z9qkUpSLe0zmnuNawyoS1NVbGW06Z8O68hsaZh6bSHYf/+8atFEIG8bEmVlqvfhJesdggnJpyi7zvx+45GUAYB9sf+zHxYOm7ozhx3ZieRAVhTrsqabFtT60EQQGte8vfulEWAe3mJFOA6Y1egXJctZ81pcQRs7JqxH8zEBtvRpi/p5xYCfm7CCMKhBrw2Cvi4SEhWjesNXKr7sqHBTlR/7eToE+Ugmrixfbd0Z7EfJxEF7YbybH0C4OdRJhK1OOSzMU7mYRykjHNW9aJoWMcjbGCCM5xjiotoAJWhDDjb/WVfAVta8BsBmSCbBu7m+I7srXwraAiHOVCCd30lzRs7st8k3pRVUBTtrinr1c3cRH56ZojM99g1sGaPhLaeabtdXKSDso04aXiMiX2W0AAeG5OEmWTx6LFss1mqbOceePM7pzjvmmCGyy6DqKjjzjF6BKVrO3kko+2Hhz7j+iiiCzbqUPwZFMDbvIYjRuuDn//yHl+W2jnVvxVtVtQ7rsJ7c4IMUsC9iZfwQkybTqcbZi2Or9j5UmGARsMBMsRDxJOKJxsKrlWnFBckdOBPQ+zP4p8wYqRfNB/AHPD94fi00V9ilLxcR6UiCmUYdZOAZaxg1UQYGRgVIgoWfRiS4huQOu5ItGKymdv+utZeHoL7atzTQ/I5KewHUjl3zQqc5IpjMRTSjalyDIr7qPzFrPuyIpzarK5pJmYm2AmiKnAW02mC5W4o3afYxZ+H8oJU6FnWLSd1RmekEjMM4CfgRPiC7ULCOW1qkVgBdhD+Of7JPvv11JA1eLjzZylZL3W2sxjbUlL3gKYuHru94tfK3fBJZ49slLWhp02kVSsbr8tLc8Bh8vI8mZRPLKbuD0h6eVPTiiBPWm6ihb3pDotbJ3p0w7j38FffKCNhzYGCQHpBbADhExdHrh3/uUn9mjMTYlX7DlkIIG8cw7FD5iX0jqidAPaaVAVt+urWgxB/2d1v/a37P1VA8TNuHILkbVka9EoFqMgG1fJKb9nj5SiSvC9COIm1gjPy4OB1m+i9EKdR7oB8lUHVhAhpL4SooxCs5l++DchEt1BjJb+Ak14lwo64XFu6ejF0zxnr2hVaMSVYVcQxLRNeLUCMF+5PNr0ipUrAC8aju9XizX5dm06Snrt70vd8Q/3VZVhTLkibRNLYZAXvpIfDVTmsdWOuqtdLunQS5XufOkzHxfzp0Wr2I3hwjlnfKA3+Bwn9Rcs=",id);
                    var JZELJsuFhoKzMH_query;
                    JZELJsuFhoKzMH_query=qCompressed(1.0,"&24c$eJx1kV9TqzAQxb9M7uO901Ap5TGEUBksrRs6Y31hAoklaqENabV+evlTHWec+5jdPXt+e/IncNH9SZnLcsYLVLyqWioZmWZPMJ10NewgqVuxL/TuJKxu6lBYQfDS+d3JLgfF8RStIF7EKbnLQ7ZmachSuuU+aoze6Vq8tsNilwukaqvtpVcFArHvB79BLFywjqbSrW3MWJwjCoxk8SrtGs1BmcEyloGDYkkwx/jfDEXlvGzX0SyZ7Nqpf8y9N23U6tC5H/sTh0US8YRl9DZnaRZnW65Q+6JsWY0AseQlmhwnovkAXQWeCy7MwIM595BuuRXGZuDTcnT0UVSQgGO7bS1xNvQl95oDe7fmJBWUPTNZ59djrtHGtW3GBAD3MYIDU7ghzlC5eoEPBZQgQXUw58tHtIyS6N4vH/879J48PyaJfmgyxcClXpdhRCgb537Qls+xuynOb5xPn87rnpZWYv+kTEcrUHDXfVc+CL9NvsR/sULRajG/3W3O9FiRcFvk3g9Vf+Unq327kg==",id);
                    var VhgZKkWmTjDIYj_query;
                    VhgZKkWmTjDIYj_query=qCompressed(1.0,"&304$eJx1Ul1zojAU/TPZx+0QLKCPAYNlqGhvYHbtCwMkSloVDdHW/voNaFs72z5lcpNzz8e9v3wHPRyEOk1dVqJyLbZc8FA1G4IDa+qC1Z8Owzbisi02pVwdCi2b7bjQBcFT+/+X9LQTDA/QDKJJlJD7fEznNBnTJFiwEWqUXMltsW6J3TcukNhqqU8dyi8Q/biwW0THE2pU1bLVjToXhygAStJolpiHZidUTxlx30YRJ5hhfOOisBpW7Tx0Y2vVDkb73HuRSsx2hn3fWe0bccRimgZ3OU3SKF0wgdpnoav6LCDirELH01s4DePwYVQ9dlrBARc8GMIISqiAgzCfXuOnxziWf5tU0M8PQXXWMkJhSXyG9aLVxM6C59xrdvRVqwMXUBnz7A+dp/nF6CX+aKubc+yAu4jBhgHcEgzYAifwTDAhCehFCfau+vT170RUT5GTlccXxgbL47wTEdTFZilUD/bvzXx6EYDLD2b7k/lH99beKpo3kLXvOWYXSsSFkscvG2QsgF2+o5mHZMt0oXT6Lt6MlMzP7DZbohQyerUyBoiXX/38xhyFs8nwbpUdg31Nxosy966MfJ9CjwKOVbqv1plOBrrpUGA7/wD87/Aj",id);
                    annotation { "Feature Name" : "Chamfer 22" }
                    chamfer(context, id + "F6lQ2pIKHHBilZL_14", { "entities" : qUnion([QQkZQdDcIpOSXk_query, xNfQiYdcBdpMlT_query, HrIqBSTCDdwAqj_query, DaxGSCXquHGQvt_query, aCfAYhibucUfFX_query, ByhvepFPlEzqWw_query, JZELJsuFhoKzMH_query, VhgZKkWmTjDIYj_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F6lQ2pIKHHBilZL_14(id));
        features.FqUSQi8XdqZabRA_14 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YpVGYlxOUBNLye_query;
                    YpVGYlxOUBNLye_query=qCompressed(1.0,"&296$eJx9UV9zojAQ/zJ7jzoGidTHCIEyPUETnJ73wgSS1nhKEGKt375B727mejN9y2b392/32wLD+qy66xLzCqTq9JuScWeOxAsnyxlHHkjdi2OlX8/CatNEwgqClt7/neLaKo6mkLM0STPyvYzoimYRzcItn4Pp9KtuxKEnviPGXIBqrLbXAbUQQP8W3AcaJdS52enemu7++QAho6RI88w1TKu6m2QqFx6kkiCO0HgGsU7azFutybP4YepNObnoTuWtUz8NEW9EEvgTLcLHkmZFWmy5gv6XsvXubiCVvHZEm8vkTPLJ/jE2ojLWmuPgmWE2YwF7YHNWsZpJpvgITcdTsKb9ou/DQb3YLwYwuN3sLMNh4MLHJKTDEA9A99yKzsZsHtb3jHOIg8s+y/YZFdW+2DyVE9PSd9udpWL1sCWyKgeGmxwaDsU8NmU+Qf8a+EM4UhDnOEp6cWmyBp9X2zL4ba0ej5AP63Wl6em4kzj+6eBIfMKjF4hnoiL5e4/filOh5EDgzsuf6aq4efkMG3mzceCiVMYclGhMu7g/HAzDkrKEfgCIvtBw",id);
                    var NYoBNxpNPAiUAy_query;
                    NYoBNxpNPAiUAy_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Extrude 13" }
                    extrude(context, id + "FqUSQi8XdqZabRA_14", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([YpVGYlxOUBNLye_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : 24.099999999999998 * millimeter, "endBoundEntityFace" : qUnion([NYoBNxpNPAiUAy_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "startOffsetOppositeDirection" : true, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FqUSQi8XdqZabRA_14(id));
        features.FP4QhaETVgGIvmu_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFP4QhaETVgGIvmu_15 = { "dIcNsh0ksH8H.bottom" : [-0.0012166882549737034, 0.0020000000000000026, 1.0, 0.0, -0.005783311745026299, 0.008216688254973702], "dIcNsh0ksH8H.top" : [-0.0012166882549737024, -0.021000000000000008, 1.0, 0.0, -0.005783311745026298, 0.008216688254973702], "dIcNsh0ksH8H.left" : [-0.007000000000000001, -0.008756487746722996, 6.123233995736766E-17, -1.0, -0.010756487746722998, 0.012243512253277012], "dIcNsh0ksH8H.right" : [0.006999999999999999, -0.008756487746722996, 6.123233995736766E-17, -1.0, -0.010756487746722998, 0.012243512253277012] };
                    {
                    }
                    var QqxRKWsReaMpfC_query;
                    QqxRKWsReaMpfC_query=qCompressed(1.0,"&488$eJyVk91ymzAQhV9GvekMDMJgzCXGImYSfiphN+TGIyPZVhMQAdmJ+/QVdpq4TSad3oDEsrtnPx19mbrg2553x8Qja8B4Jw6cRZ2sQytxsRXY+u0RaF2GIlrxPnDOfwxPQgFvlFDH4tjyKQXodUMcgGZXSJfeiV7J7vxxAkKMgiLOUh2QLe+oErKJ2dQGMQsggdD0TGi6pl6MQXRbH6x+Uj6rXc/ix5X3IuVrzbstjwpP9Ec8nv/I7H2Xr6wn0fGsJT54HMY69WOAXKMinK9QWsRFSTjo77mqdmedMSOVbrO7yuTPp+k3+056a6mUrLGNR9jBLh6HvlZlUNNYm0ZlGsw0uOkBUbedaBT2iQfiJMdxWrwxeUvGE+xjitfEgI45Akq2F7GNjkHrn2kOeOAb9f95LujEdvc+kUAbMNHTei22+xP9GVU0gIn9PnJCCEcgw/FVnAY3qxnKUTpDaVhqylI3EA190IbADMMRhmMMfWyHjj77KAjR0FcDEj1RtFPRBzD1KfsgmlRpsLS9fVZm1324smSLnlW3Z1zz1YYJ8tVQTc86/suOiG21HeFHLD5qZWxAdM/KQyKX/p0j28P9Cr4Qq7TpDFiBpsfuaHMzv5kvifWZC2y9gh44IcWwGvhhqClwDDcBxDbTyfZnWmwPRLyY4wXPF5sY96PdIEbfJ/Id5cVp4s9KGKPhpvhgLeUDp41sp+eFLuGCBOEr9FuVdQLkvJzLNJuVFyU3pmYyF4fFzt1OlmyeBOuaKh7KpuGVvrVZeyo4WyRJqecbzIBuC4T/NMOrUFIB0fSKNhVPaa29A+CF9krrlW1OleLdINQBYZaXvwCUFVvL",id);
                    annotation { "Feature Name" : "Sketch 15" }
                    var sketch = newSketch(context, id + "FP4QhaETVgGIvmu_15", { "sketchPlane" : qUnion([QqxRKWsReaMpfC_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "dIcNsh0ksH8H.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "dIcNsh0ksH8H.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "dIcNsh0ksH8H.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "dIcNsh0ksH8H.right", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.top", "localSecond" : "dIcNsh0ksH8H.left" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.bottom", "localSecond" : "dIcNsh0ksH8H.top" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.left", "localSecond" : "dIcNsh0ksH8H.right" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.top" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.bottom.start", "localSecond" : "dIcNsh0ksH8H.left.start" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.bottom.end", "localSecond" : "dIcNsh0ksH8H.right.start" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.top.start", "localSecond" : "dIcNsh0ksH8H.left.end" });
                    }
                    {
                        skConstraint(sketch, "dIcNsh0ksH8H.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "dIcNsh0ksH8H.top.end", "localSecond" : "dIcNsh0ksH8H.right.end" });
                    }
                    {
                        var vLLkAFsCxVEUQf_query;
                        vLLkAFsCxVEUQf_query=qCompressed(1.0,"&294$eJx1kV+PojAUxb/M3ZdNJBRB9BGhDOwO4LQ4I0+k0KrdlT9CdfTbb3UmGyebfWnae5LT3zn329KBl5MYrolLK+BikGfBw6FrfDOZUWQ+jjDfidFDWnGIeTspA9Eqqa75tRdLBvjvg9qAgyesLfdyVN3wMZyDT7CXx1mqha4XA1Oya2O+tCDmHqIIGa6BDMfQlxmEm+ZsjvPiovYjj4+l+4nyvRHDToQ42/y6vET522nx49CW6F0OIuvpAo63OPf/ONCfOPejEqd5nBdUwPhbqHr/wRlzWhs2pFXx3Oax5VIuDmKriEWmxCYOmfkLzTRhxqQyJrUx4cZEGC7Iph9kq8iCuhAnKxKnOUUWcDmyppK70z1TwBTzUGL9q9zB0BQyEj/FqfdcBniF0wCnfqHZu0HuZMsOumbCieXbusjQ8/F/gHRPCwjNYxQd7G4aVOd87ZSo6/FFDScuNCMD+oZXeXk3QdMbEzHvO7Q/7ZdZUDzYb40thJE8r/fObv7Ko8SrGqaE37WtqPUms167OhCsk6QgyL5FwZsck69RdImI3VxpDbIdFWtrkbJGJwf0kKPW+F2/YkqJodW+NvjZqvgDbs7Q5Q==",id);
                        var cuAoOlvXeiKNtR_query;
                        cuAoOlvXeiKNtR_query=qCompressed(1.0,"&334$eJx1kl+TmjAUxb9M+tIZGaMg+sifsLIVcBPsyhMTTNS0EjBEV799I9odO21fmHAuOfd3z+WL74C3E1fXxCUVYFyJM2eRaupgmEyMUh24ZHfFg0ZzCRw+f4bYjnd9xcHD25NQwKUW+ppfW+5TgD5fiA1Q+IKM6V50ulF3cQoCjLw8zlJTaFquqBaNjJk/AjHzIIHQci1oOZY5TEC0rs/Dblpc9L5j8bF0Hyhfa652PELZ+sflbZ6/n2avB1nCD6F41pIZON5G7PsxQL6hPJiXKM3jvCAcdD+53uzvnDEjG8sGaVUsZB6PXML4gW81HmMbO3iC3YAapkFlDTbWgFkDbg22lgtE3SohNabEBXGyxHGaEzgCTHS0rsTu1M8UUm0uJ6O/Kz0YHIMMxy9x6i3KEC1RGqI0KAx7o8ROSHowMWP+m8Q0Eh3RVOnoH1AmqxmIhsf5/GA347A65yunhE2LLlqdGDecJnZvWT728VhyLHXTr3KCRxiOMbQxpHgcOGZzkRegewIYMnOfAvKOlnnZ6/9P5w6ynvjX6atutueJX/MbSLCn9Zar3shfmFl7FNPxFhAe9hT2o7WfhcWT/dbagmguzqu9s5t+Z/PEq2qqedBIyTfmt8pa4+qAcJUkBYbOLVe0zhH+M9fPHDdAyE5TueEprc0WAHwagxn6pl1SrbmSxtYGQbYsfgEBYALB",id);
                        skConstraint(sketch, "ZVdwkBR3B3hy", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(vLLkAFsCxVEUQf_query, cuAoOlvXeiKNtR_query)]), "localSecond" : "dIcNsh0ksH8H.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-3 * millimeter), 'expression' : "-3 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -2.594272266518855, "labelDistance" : 0.023797682411397278 * meter });
                    }
                    {
                        var ZwgpzfEMvQMysp_query;
                        ZwgpzfEMvQMysp_query=qCompressed(1.0,"&295$eJx1kc2O2jAUhV/mdlMJK4YEhmVInEnaScLYoUNWkYkNuCU/OIZCn76GGVVUVTeWfY90/J1zPy08eD1JfU1nbANCanWWItJdEzjplGHncUTETg4+topHndvJOMjWKHMtrr1ccCB/HswFEj4Ta7lXg+n0+/AJAkr8IskzK3S91Nyork3EYgyJ8DHDGM0QRh6ylylE6+bsDE/lxewHkRyr2QfK50bqnYxIvv5+eY2Lt9P8y6Gt8E+lZd6zORxvce7/CWBfSRHEFcmKpCiZhOGHNPX+nTMRrEYexC9SdeUvN71sc612e0PHdEJd6tFpMLdQI45GGzSq0UigkUQzUE2vVWvonM0gSZc0yQqGxyDUwJuN2p3uoUJuuI/T8b/KnQxPIKfJc5L5L1VIliQLSRaUFr6zCKrlB9szFXQcuLbJyA/If4BsUXOInGMcH9xuEm7OxcqrcNeTi9EnIS0jB/ZGlkV1N8GTGxN17kt0P+wXeVg+2G/RFqJYnVd7b/f0TcSpv2m4kUHXtrK2q8x76+pBuErTkmL3FoWsC0L/jmJLxPzmympQ7WB4W8uMNzY54IcctcXv+iU3RurW+roQ5MvyNyN60cY=",id);
                        var ZouciyWtibrEwK_query;
                        ZouciyWtibrEwK_query=qCompressed(1.0,"&335$eJx1kluzmjAUhf9M+tIZGaMg+sglHDgV8CTYI09MJEHTysUQrfbXN6I9Y6ftCxPWJmt/e20+uRZ4O3F5jW2yBYxLceYskG3tjeOZVrYH3rC74kCt2QSOnz9DbMf7oWLh8e1JKOCNEuqaXTvuUoA+XogJkP+CtOle9KqVd3EOPIycLEoTXWg7LqkSbRMxdwIi5kACoWEb0LAMfZiBYFOfx/08v6h9z6JjYT9QPtdc7niA0s23y1uYvZ8Wr4emgD+E5GlHFuB4G3HoxwD5gjIvLFCSRVlOOOi/c1Xu75wRI6VhgXDJRZv/NONLlUqx2ys8xSa28AzbHtVQo60xKo0RM0bcGFWGDUTdSdEoTIkNoniFoyQjcAKY6Gm9FbvTMJRPlb4cT/6uDGRwClIcvUSJsyx8tEKJjxIv1/CtRhANPeicMf9NohuJnigqVfAPKB3WAgTjYxgezHbqb8/Z2ipg26GLkifGNafO3VkVj4U8thw1qh12OcMTDKcYmhhSPPUsvbrA8dA9AQyZvk8BeUerrBj0/6dzB9nM3Ov8VbXVeebW/Abi7WldcTkYuUs964CiO94CwuOBwny0dlM/f7KvjAoEoTiv99Zu/pWFsbOtqeJe2zS81P9V2mlXC/jrOM4xtG65ok2G8J+5fuRYAtH0ijYlT2ittwDg0xhM07fdiirFZaNtTeClq/wXN7wDog==",id);
                        skConstraint(sketch, "ss8yXrCWEhax", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(ZwgpzfEMvQMysp_query, ZouciyWtibrEwK_query)]), "localSecond" : "dIcNsh0ksH8H.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-3 * millimeter), 'expression' : "-3 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.9209255418186629, "labelDistance" : -0.02355395864108372 * meter });
                    }
                    {
                        var SnhNZFSmtaWQcM_query;
                        SnhNZFSmtaWQcM_query=qCompressed(1.0,"&755$eJydVduWojoQ/Zmcl7MWLBJu8ogYhPaCHbCnmRdXkKj0yEWI2vbXn6BON3NmmjUzL9ySqtq1d2Xzz1AHj0dWX2ZmmICU1dmJpW5d5o4y04liq/c76rwbIVS6W3G6ZY0Nbzvaa0gBK3jGL9GlYkMK8PtLqAE8GmNRapc1vKxvHwfAIdiO/GAuFsqK1ZRnZeGnQwT81IYhhLIpQ1mXxYMB3Of8pDSD+JXvmtQ/rMw7lH9zVm+ZG5lZcyGG9xKgY71YKeesZkEVWuDQtnmtl4JwgiPHW+F55EdxyEDzjfH17obTT8O1KLMbB+XbefiIvpZmUnJe5gQRlWhEJ4ZjCVQSlaVEltaylMoSk02Q5VWdFZxYoQn82YL48yiECKRZQ/Mk2x6vXY0opzacoZ9XrtCgCgLij/25PV2N8ALPR3juxAJ9WWfbrKB7QTRJCXI0QaVrO/gTQIIpC7iD9dx+QuYxiINJ46yUssKvvD6mTGCkIPyCF9GqTdKKSmBXwp5eRWppA1wcPL+8PnrRl6P1sC9WkFiEkkRQpwJvyrIyftNmr5uAl1Ufb0iVJWgCEQwVAtWWGQI1AnUCDdEpQiIY0h4kSAGucvC8vVaqo+QULfUrFJj29USQ8g5XgjqYJ/G0iHxkhoKazi7tU1ysg4ug5FqxD6qELDHDFkjKcs9oUVbD24MQQgczTMZ/pcGj7eFkaUWbs74fZx0NJGQAtazyonHs0yHCfRKosFcCtbev7xKcxvzhK9SDWFtuzw93CXoJUQ0R2RLD2tLqQHRs/s9YXLoWxqL9CSMOfIKT0VtwdqfjZ9RlRMg8dYdDLV8UF7yZ9jJCPxj55fho7J5XUm9cd9Z09JtxGtizDf+bSB0IM9j9IvQn+cSqQnSd6AOiJ+9yCH/KmpDTmrs9klYwKi1vWU0y/O0waalsjdpefDiGQgz9I+kaZEXDabFmc5oLJwPwU1/aqS/14cgJT7L1QF+hslpQzlndHgcNOMEi7h0djf44Ot/bVq6nR7u74zAYxZ0MG1mMh5edljt9O3hKvZmd5JQzpywKtha/oqC6nsXRcjaLBYGtE+NncXJ+dOIOLoMYZgedgKYlLR6D/gd20Bcl",id);
                        var AhmGxvWgLblXDr_query;
                        AhmGxvWgLblXDr_query=qCompressed(1.0,"&297$eJxtkV1vmzAUhv/M2c2kIEwgJJcETII6PmrTquwGOdhNvA1MjZM2+/Vz0q3KtN0gc450zvOc99M6gPuj0Oc8pDvgQsuT4KlWfezaCnJvS5jvxRQh2wmIe/lSBmIw0pzr8yjWDPDHD/UBJxtsRx7kZJR+Ly4hJjiqs7KwDTUKzYxUQ8bXHmQ8QhQhJ3SQEzj2sYD0qT+507J5M4eJZy9t+Bvlcy/0XqR1KKczWWy/ld5RV637KrUoR7qCl4vOdR8HeofreNvios7qhgqYvgvTHd45M047u+awKdXP1/W991WFO2WM6olH5sQnAVnEK0s1Y85s58w6Z8admXBCkP2o5WDIioaQ5RXJipoiD7icWL+T++PVKmGGRSj3/u1c0dAcSpJtsiL60ia4wkWCi7ix9ErLvRzYD3towv+Q2EVyooZpk/4Hyl5rBemyK6JHLzyWTXk3xa2rRvxm9JELy2kPH1XtJRGC5hcq4l5z9IkX+zardZk0N8bPzjOkW3l6OAT75SPf5tGuZ0bEahhEZ9MsRzszgOQhzxuC/IsMfqox+VvmA74DOUyGDZ0oWG/VAd1IdJZdjRUzRujBjvUhLqvmF0W30tY=",id);
                        skConstraint(sketch, "IwkOOdhMhLr3", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(SnhNZFSmtaWQcM_query, AhmGxvWgLblXDr_query)]), "localSecond" : "dIcNsh0ksH8H.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : -2.2392234152982176, "labelDistance" : -9.327976223830609E-4 * meter });
                    }
                    {
                        var TMbeKSCicIUrBY_query;
                        TMbeKSCicIUrBY_query=qCompressed(1.0,"&296$eJx9UV9zojAQ/zJ7jzoGidTHCIEyPUETnJ73wgSS1nhKEGKt375B727mejN9y2b392/32wLD+qy66xLzCqTq9JuScWeOxAsnyxlHHkjdi2OlX8/CatNEwgqClt7/neLaKo6mkLM0STPyvYzoimYRzcItn4Pp9KtuxKEnviPGXIBqrLbXAbUQQP8W3AcaJdS52enemu7++QAho6RI88w1TKu6m2QqFx6kkiCO0HgGsU7azFutybP4YepNObnoTuWtUz8NEW9EEvgTLcLHkmZFWmy5gv6XsvXubiCVvHZEm8vkTPLJ/jE2ojLWmuPgmWE2YwF7YHNWsZpJpvgITcdTsKb9ou/DQb3YLwYwuN3sLMNh4MLHJKTDEA9A99yKzsZsHtb3jHOIg8s+y/YZFdW+2DyVE9PSd9udpWL1sCWyKgeGmxwaDsU8NmU+Qf8a+EM4UhDnOEp6cWmyBp9X2zL4ba0ej5AP63Wl6em4kzj+6eBIfMKjF4hnoiL5e4/filOh5EDgzsuf6aq4efkMG3mzceCiVMYclGhMu7g/HAzDkrKEfgCIvtBw",id);
                        var AfFJgUZmeAYxne_query;
                        AfFJgUZmeAYxne_query=qCompressed(1.0,"&349$eJx9Ul1zojAU/TPZRx2CfOhjxECZKmqC03VfmEDSGhcJhVhrf/0G1K27nekb4eTe85UfUxesj6I5Lzyag7wUFRc8bNQBwcBauBTagMuWHXL5cmRaqmrGNENwYX9F0nMtKByBJYmjOEHzbIZXOJnhJNjSCVCNfJEVK1tk94sZEJWW+txNTRnAfw/UAXgWYaNmJ1utmsvPMQgIRmm8TAygatH0lDGf2iDmCFIIhx4Il+4satmpSir3uNpm/kk2Ylkb9tfOYr+IA/qI0+Ahw0kap1sqQPtb6GJ3ERBzWphF63Uu8ethx93wV660VodOM3GJR3wyJhOSk4JwIugAjoYOKMWz/gSD4qJnAkKP5Wj53rpv6WsqeOarGr/r5sgFKUwA9Amv0uxq9hp9XGl1jT4HXDTy7VpHl5pHYBc9scmIOMj5V9ONdiBAKKM6sVdr9MR+qmKTWVe1xXAAHbA5WUe0tPYPoWL/2YLi5su2hiOgVf3dhQH0wHe4C0znO5NM4JtSQxTg7hb1gWypZo0O70RDk5Z/2ifJPsEs36ebx051VztaZd1oT3RvHxJoGWab3aj9u1B7sk+wpxnA8dA3reRKlYJVqp5ePsyYCxaYRPhrmGMQzvVmOymfo/iDO0HVdRjKshS6Z5vOzQvvK/wDOOsE7Q==",id);
                        skConstraint(sketch, "j5788tqwJMth", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(TMbeKSCicIUrBY_query, AfFJgUZmeAYxne_query)]), "localSecond" : "dIcNsh0ksH8H.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.7413785913861315, "labelDistance" : -0.005344233937561512 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFP4QhaETVgGIvmu_15);
                    skSolve(sketch);
                }
            };
        try(features.FP4QhaETVgGIvmu_15(id));
        features.Ft9w2pkcI42SmyK_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var vrdrgQKXHZkluR_query;
                    vrdrgQKXHZkluR_query = qSketchRegion(id + "FP4QhaETVgGIvmu_15", true);
                    var tRzjmQCmdoRWJt_query;
                    tRzjmQCmdoRWJt_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    var ZDmvSTtpIAWOxs_query;
                    ZDmvSTtpIAWOxs_query=qCompressed(1.0,"&1ff$eJx9UdluwjAQ/JntIxEJCdDHHA5ELTnsII6XyIldcAtxDkeUv28CVVW1Eo+7szM7O/vkWJB0vLmuLKIbwERLz7k4dFQJWXpUUVtfGf+R9Fpxok8gwsEiCO3XzEMxCj0UujvyDLIRB1HSU2tb7rgXpsBLJdR1YDkU0E9BTEDeApEcjqJVsrk35+BiZKdBFPaArHhzWxkwx4CA2TrRdW0KvlhUoREn9oZuZbHOxhfR8Kjqt9fDOTchBuQFpe4yQ2EapDvCof3gqjjeDQSMFL3Q+jLu7Gj8vvQlzaVS8jx4xia28BTP8BxTnOMCMzLSDW0CSlYPcBNO/E09GLCgz+b4Z8LN71eNGPiR5S1aeinD0uriXTb75hbaqI87SXKB6vORWf4em+60z8+JvN1vFUN7Br9ek0TMt6ze0xzbmW7KCn2qpmMc5/03yAbFaTYwvwA6T6MS",id);
                    annotation { "Feature Name" : "Extrude 14" }
                    extrude(context, id + "Ft9w2pkcI42SmyK_15", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([vrdrgQKXHZkluR_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([tRzjmQCmdoRWJt_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "startOffsetOppositeDirection" : true, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([ZDmvSTtpIAWOxs_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Ft9w2pkcI42SmyK_15(id));
        features.F8Snl88DTP5mfhP_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var IRQabTidObJgtX_query;
                    IRQabTidObJgtX_query=qCompressed(1.0,"&3f4$eJyVk11zojAUhv9M9lKHhA/xEiEg0wqYYFu9YQJkC1UIQqx1f/1G3e103W5n9oqPc973fc4JfJuZYHng/Wlh0hyUvK9feen3onF0V1uYRHPQ+UohAmU9sCavnw9M1qL1mGQOXKC/K+mp4xTqICZhEEbOfebhBEcejtw1nQLR1891y3aDY12MGeCtrOXprJoxgN8fqAGwF2BFVdWDFP31pQ1cgp00jCNVEB3vL5FhOUMgLB1IIRxbwK+DLkLJ0nlkT6JYZdqx7nncqfT9edSLUQnoHU7deYajNEzXlINhy2VRXQHCkhbKaHXUDk6svcx9wXIhpWguSzGJRSbEJlOSk4KUhNMR1Mc6kKL7om6AHf8uv2gwgdpNddPhFtepRhz4sekFAzu2UWseknU2+aUtxiNogOUyr/G+qUrT39yEQPs9hateGxDTnaj9+o6LP6ag8RT4+xVd1vZTud+wnDgZNESH32R/KDkp1GnRR5yk2Vl5CYHnb4AgohPDgZ+Rowt5YiwrhtOH5yB8bQ4ZND+gW6AMi2iotO0wt+dKj7QbA6QDX06PqNsWoYFoc7q7OiD9tnuE2HiipsiF2HHWim52vVHoJlhgEvwXdeMY1Yb6iwcv5au7D9SgEa+tFnrxD38n/0U8BPcWX6HwyHNcGL+JVZpFNKKX7zJlV7eDZG3BI9aoXwfAPw4kqHJtMx3aQ2EPpM+gJbqEScn781QGcONk/SlCCXykbfu6wlCb7V4emJIqBB39BBYfNCM=",id);
                    var TtLrRVofGatZGq_query;
                    TtLrRVofGatZGq_query=qCompressed(1.0,"&1ff$eJx9UdluwjAQ/JntIxEJCdDHHA5ELTnsII6XyIldcAtxDkeUv28CVVW1Eo+7szM7O/vkWJB0vLmuLKIbwERLz7k4dFQJWXpUUVtfGf+R9Fpxok8gwsEiCO3XzEMxCj0UujvyDLIRB1HSU2tb7rgXpsBLJdR1YDkU0E9BTEDeApEcjqJVsrk35+BiZKdBFPaArHhzWxkwx4CA2TrRdW0KvlhUoREn9oZuZbHOxhfR8Kjqt9fDOTchBuQFpe4yQ2EapDvCof3gqjjeDQSMFL3Q+jLu7Gj8vvQlzaVS8jx4xia28BTP8BxTnOMCMzLSDW0CSlYPcBNO/E09GLCgz+b4Z8LN71eNGPiR5S1aeinD0uriXTb75hbaqI87SXKB6vORWf4em+60z8+JvN1vFUN7Br9ek0TMt6ze0xzbmW7KCn2qpmMc5/03yAbFaTYwvwA6T6MS",id);
                    annotation { "Feature Name" : "Extrude 16" }
                    extrude(context, id + "F8Snl88DTP5mfhP_15", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([IRQabTidObJgtX_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([TtLrRVofGatZGq_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F8Snl88DTP5mfhP_15(id));
        features.F6ltQmAtDlYATYR_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BOWBOoWxQfAXef_query;
                    BOWBOoWxQfAXef_query=qCompressed(1.0,"&2f5$eJx9Uk1z2jAQ/TPbI4wlLDBHYcvE02JgZSYhF49si6AWLGNMU/59BWQylM7kttp9+z4kfZswWJ50e54xWUClW/NbV3Fr95yGnusRCpU5qn1h3k6qM7aOVKc4mdH/J9m50ZIMYI7JNEn5jzwSC5FGIg3Xcgy2NW+mVrsjZ1diBbruTHe+bE0UiM+D9EFEU+HcbM2xs+2tGUCIgmfJPHUD2+j2KplUEwpJxYkkpD+E2EyblC6W/Fm92HKVe++m1fPGqR8uEa9EFcjvIgufcpFmSbaWGo6/dFdubwaSSpaOaPXunfjc+/kUW1XYrrP7i2dkOMQRBjjGAkusUMseGfQH0Nnmi7kPO73pvgAwcHezfUCE5S1VT0M8Z9H0qN7rtGanxToffeyW/R7xYbksjDjstxWLX5GFI3d/MQ/FPQvtjyE+rOTSBC/V4VUVyHPi20b86dpTpbF0ryGfxSLLL5tXH4TTGUWKA/T5EImHhCLxkbhaPUQhwWcW7RwF4BY9Tj5oCNLhHZh6d2qXd0YqN5DhStx9F4cn+t8APUohDmS9C4IoW7D9ZrvICXPClDyiezToj1ziwtqdVrVtJrfCCTOYCZyKv3m46E8=",id);
                    var BUDpuvbfKaOOlx_query;
                    BUDpuvbfKaOOlx_query=qCompressed(1.0,"&1ff$eJx9UdluwjAQ/JntIxEJCdDHHA5ELTnsII6XyIldcAtxDkeUv28CVVW1Eo+7szM7O/vkWJB0vLmuLKIbwERLz7k4dFQJWXpUUVtfGf+R9Fpxok8gwsEiCO3XzEMxCj0UujvyDLIRB1HSU2tb7rgXpsBLJdR1YDkU0E9BTEDeApEcjqJVsrk35+BiZKdBFPaArHhzWxkwx4CA2TrRdW0KvlhUoREn9oZuZbHOxhfR8Kjqt9fDOTchBuQFpe4yQ2EapDvCof3gqjjeDQSMFL3Q+jLu7Gj8vvQlzaVS8jx4xia28BTP8BxTnOMCMzLSDW0CSlYPcBNO/E09GLCgz+b4Z8LN71eNGPiR5S1aeinD0uriXTb75hbaqI87SXKB6vORWf4em+60z8+JvN1vFUN7Br9ek0TMt6ze0xzbmW7KCn2qpmMc5/03yAbFaTYwvwA6T6MS",id);
                    annotation { "Feature Name" : "Extrude 17" }
                    extrude(context, id + "F6ltQmAtDlYATYR_15", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([BOWBOoWxQfAXef_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([BUDpuvbfKaOOlx_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F6ltQmAtDlYATYR_15(id));
        features.FCzaJtIYcaQh3IE_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var XVrTdOcmwTtnTj_query;
                    XVrTdOcmwTtnTj_query=qCompressed(1.0,"&262$eJx9UUtzmzAQ/jPboz0IW34cZRAO04aHRCalF0YgNVaLEQFR1/8+iulkMulMbtr9XrurLwcM+aSG6z3mNUg16D9KRoM5B57rIB+kHsW51k+TsNp0obCCoHv/f6S49oqjFaQsPsYJ+VaFNKNJSJOg5Hswg37SnWhHsrkZC1Cd1fb6qjoIoG8FXwMNj9TNctKjNcPc3EHAKCniNHGA6dVwi4zlwYdYEsQRWm4g0sc+8bOcPIrvpnmovIseVNq79OfXBW9GEvhXWgR3FU2KuCi5gvG3ss1pHiCWvHFGDxdvIqn36y4yojbWzsdgmG3Ylu3YntWsYZIpvkCr5Qqs6T/B19Cqn/YTAgZ3m9MHRtDMWy0URCkOj6O4dEmHp6ystv+0zXKB1pDntabP55PE0Y8PIWj3lqIcVwDDwdbdNyIBfZ/iL/cQbVqbn4kN25IUJasQNj39a4dJKta43+KPNCuqmxIz33snX/j+cuscamNaJTrTH+aHk60hSLPyBd+hwLo=",id);
                    var IIOkJEasDLFFIA_query;
                    IIOkJEasDLFFIA_query=qCompressed(1.0,"&1ff$eJx9UdluwjAQ/JntIxEJCdDHHA5ELTnsII6XyIldcAtxDkeUv28CVVW1Eo+7szM7O/vkWJB0vLmuLKIbwERLz7k4dFQJWXpUUVtfGf+R9Fpxok8gwsEiCO3XzEMxCj0UujvyDLIRB1HSU2tb7rgXpsBLJdR1YDkU0E9BTEDeApEcjqJVsrk35+BiZKdBFPaArHhzWxkwx4CA2TrRdW0KvlhUoREn9oZuZbHOxhfR8Kjqt9fDOTchBuQFpe4yQ2EapDvCof3gqjjeDQSMFL3Q+jLu7Gj8vvQlzaVS8jx4xia28BTP8BxTnOMCMzLSDW0CSlYPcBNO/E09GLCgz+b4Z8LN71eNGPiR5S1aeinD0uriXTb75hbaqI87SXKB6vORWf4em+60z8+JvN1vFUN7Br9ek0TMt6ze0xzbmW7KCn2qpmMc5/03yAbFaTYwvwA6T6MS",id);
                    annotation { "Feature Name" : "Extrude 18" }
                    extrude(context, id + "FCzaJtIYcaQh3IE_15", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([XVrTdOcmwTtnTj_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([IIOkJEasDLFFIA_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FCzaJtIYcaQh3IE_15(id));
        features.FimQidqpCPMX8qF_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var GDPQmMIORACqWU_query;
                    GDPQmMIORACqWU_query=qCompressed(1.0,"&3a2$eJx9U11zojAU/TPZRx0SQfERMSjTCpjgtvaFCSSWbIUgxLr++w1quzt2p0+E+3HOuecmP2YOWB9Fe16NKUSAy45VuXw9Mi1VPWeaeWiFvmbScyMoHIGYhIsw8h6zOU5wNMeRv6VToFr5Kmu277yxb60cyoCotdTnvmvGAP78oTbA8wWmOShlp1V7DbrAJ9hLwzgyCdWI9kIZ8hkCIfcghXA4BoFcNBFK1t4Te1bFJrNOshVxY9gP/TgXIA7oA079ZYajNEy3VIDuTeiivAoIOS0M0OZkHb3Y+rUMFMuV1qrqNRObOGRMJsQljOSkIJwOIBqOgFbNN3kb7MVOf1PgAONNeVfh59epBhwEsTNfdOxUR7VzTLbZ5NZbDAfG7vU6l/hQldwJXu5I4OSThZvaCTBrywEXrXwXPGhV5UHTMSZQXD6WBwnkH/10AmRHNWt1+qEGDacgOGzoWrrP/PDCcuJl0FYN/q3bIxck79fkJVm/vx5thQg0oTRO4sd4sTXHy86l6Dx0kXqrIYiMPIfsCDQCRgQ6BE6J7Y/NVQg8H9+mQcgQMECfcJJmffwLBPyfhehiYWKvS4bTn6+L8L06Zobir4dTwMMi6krrrVu6S9OP2B0AGoFAT0+oeStCG9Hq/HBFQPkd2wCJ4cS4lCu1F6xWzex6MModQJPHMDWO7EBKNvif5/EJgqzgjtWl9d5152niVLsyubGO/gCS5xrF",id);
                    var lVoWqCuTqRYmdE_query;
                    lVoWqCuTqRYmdE_query=qCompressed(1.0,"&47a$eJx9U11zojAU/TPZxzokgNBH1KBMFTDBbe0LE0isWCEIWNf99RvAVrft9ImQ5Hzcc29+jUywPIrqvBhSiADPapYn2cuRNZksJqxhDlqgryfRuRQU6iAg3tTznXk8wSH2J9gfr+k9kFX2khVsXzvDsbYwKQOiaLLm3KJGDOCPH2oAPJlimoBtVjey6jdtMCbYibzAVweyFFUn6fERAh53IIVwMARuNi19FC6dR/Yk01WsnbJKBKVSP7TldEQc0AccjWcx9iMvWlMB6lfRpNvegMdpqohWJ+3oBNpu5kqWyKaReeuZGMQkQ2IRmzCSkJRwegfRQAeNLH84N8BebJofLphAZbP9dGOc9FXdceAG5mRas1PhF+YxXMfWBZsO7lTcy2WS4UO+5ab7/EkEWh8qXN21gGpbAriosjfB3UrmDlSIIYGi+2gOJJC/46kFspo2rGqidzdocA/cw4ouM/uJH55ZQpwYGrLEf5rqyAVJ2jY5Ydz2r2VbIALVVhSEwTyYrtWy63kmagd1VrV2kggkiOiOQTYEKgM6gWa7KXpzynCyFwX/z/CFu8MpyLVmpLk30SEduNZp5/s7H7NkF60eYk0lgvQrqVc08kpKkE2M8VCNoOuM8ZWRoGtx3cmXNtnAnR2NIP8LzZU/rbEXQ1m62X4vGoVkYDRXT6EPBtINiMgK37wPxafrl6Yh1AHoIw6jTuyS1E3F300K6iYlNJZbhqPfL1PvLT/GKpnrqFiAe6lfb7XXembPbiQ/CNq8mvsTKl9Tz0A0Pz/0DPrmk9qdbg8sNQyJlHvBClmO+oVybgIazr1IWdXT79pykbFpsbftSRSa+WYb9jJI/wfY51jH",id);
                    annotation { "Feature Name" : "Fillet 17" }
                    fillet(context, id + "FimQidqpCPMX8qF_15", { "filletType" : FilletType.EDGE, "entities" : qUnion([GDPQmMIORACqWU_query, lVoWqCuTqRYmdE_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FimQidqpCPMX8qF_15(id));
        features.Fhn2RSDf2QHadxw_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var zYlJkouGBznTXD_query;
                    zYlJkouGBznTXD_query=qCompressed(1.0,"&1be$eJx9UE1zgjAQ/TPbYx2CoHiMEJRpBUxwWk9MIFHSKqEQxvrvCzrtpTMed9/u+3paurDtZXvdzBiyQaiOnwt17LlRug644Rht7P9Idm0kQ1NIaLSKYvyaByQlcUBif88WoFt1VDU/ddjxrY3LOMjaKHMdv5YcyN/AHCDBirACKtUZ3d6XHviU4CxK4gHQjWxvkpFY2hAJjBhCkxmEatXEdrrFb/xdl7vcuqhWJs2g/jXGuREJYC8k89c5ibMo2zMJ3ac0ZXU3EAlWDkS7i9XjxPpYh5oX2hh9Hj1Th7p0RufUo5wWtKSCPSN7MgWjmwe4Ayd5MA8OXBi6qcwvyuagOmZ4a0Lq+cUYzp4sIPRYffK8IEvd86FKc+TqhnybtheSFmM/OM3H4n4Apc+P0g==",id);
                    var VfehCqSMbetkiO_query;
                    VfehCqSMbetkiO_query=qCompressed(1.0,"&364$eJx9Ut13mjAU/2eyx3pIAD8eIwbltKLeYGv3wgkSa5wahDDn/voFtN3Wbn3icG9+X/feL0MfLWpZXqY+xwTlqhKHTL3Uwih9HAkjKJmSj53kUkiOXTSDaBzF9CEdsTmLRywOnvkA6VK9qKPYV9QLHEsskDwaZS4NaigQe/vhHmKjMeMZ2qrK6PJa7KMAGE2iWWwbupBlKxnlQ4KinGKOcaeLQjUuYjJf0Cex0utl6pxVKWeFVT81cVqiHPF7lgSTlMVJlDxziapv0qy3VwNRzteWaHl2ajpzdpNQi0wbow+NZ/DAhy70oA8CMlhDzu8w6bjI6OKTvof2cmM+eeAjO5utsTPNUC5L9V3mYakPFFtM19ayvTzmt5rb1AAP2qYPDsVTAhgIuNR+MWD3t0iQXQczQGHvvIvjXcxEtkuW96mjC/bDlHUuIbOb4E9snqS3qd/UoqPRVweNCOAeeEHX7iakAWvoeQ+pihtRmtDGwQ2R3RGdp+2DDx76KKxjH4brXs5jGD+6KdZFqPZ7aVoLwwd7Kq2FV8m3XLjJ9UpI/Hdy/4O4/4CA6wAhQPptli56ZJCw1d9G74i9o0ntzQ4/sb+MxxWLUmzV1jeLNwzmG5TAkv1x5O9Dk84dlig8LflC9Vf56avIgKbYsz7w5hfENwfo",id);
                    var JlpYcnPNxIxNjN_query;
                    JlpYcnPNxIxNjN_query=qCompressed(1.0,"&364$eJx9Ult3ojAQ/jPZx3pIAC+PEYNyWlEn0Np94QSINa4axLiu++s3oO3ptrt94jCT7zYz34Y+WpxkfZn6HBNUqqPY5erlJIzS+5EwgpIp+dxJLpXk2EUziMZRTB+yEZuzeMTi4JkPkK7Vi9qL7ZF6gWOJBZJ7o8ylQQ0FYm8/3ENsNGY8R2t1NLq+FvsoAEaTaBbbhq5k3UpG5ZCgqKSYY9zpolCNq5jMF/RJLHWRZs5Z1XJWWfVDE6clKhG/Z0kwyVicRMkzl+j4Q5pifTUQlbywROnZOdGZs5mEWuTaGL1rPIMHPnShB30QkEMBJb/DpOMio6sv+h7aypX54oGP7GzWxs40R6Ws1U9ZhrXeUWwxXVvLt3Jf3mpuUwM8aJs+OBRPCWAg4FL7xYDfiQT5dTADFPbOmzjexEzkmyS9zxxdsV+mPpUScrsJ/sTmSXab+k0t2ht9ddCIAO6BF3TtbkIasIae95A6ciNqE9o4uCGyO6LzrH3wyUMfhafYh2HRK3kM40c3w7oK1XYrTWth+GBPpbXwKvmWCze5XgmJ/0HufxD/HxBwHSAESL/N0kWPDBK2/NvoHbF3NDl5s91v7Kfx+MiiDFu14mbxhsF8hRJI2bsj/xiadO6wROEh5QvVX5aH7yIHmmHP+sCrP8jDB+w=",id);
                    var yIctmvYYzohdmG_query;
                    yIctmvYYzohdmG_query=qCompressed(1.0,"&337$eJx9kl2TmjAUhv/M6aUOiSJ6GSG4tBUlwdllb5gAcU2rBCHW2l/fiO12687sRTJJzsfznnPyae5CcpLtZTnhBVSyVT9kFbb6QLDvLF2OMFSqE4dCvZyEUboOhBEELfF7S3ppJEcjWLFoEcXkax7QNY0DGvsZn4Fu1Yuqxb4jkz6xAFkbZS7XqLkA+nrhY6DBglo1O9UZ3d4ep+AzStJoFVuDbmTbI6NqjiGqCOIIDScQqkUT43VCHsWTLje5c1atXDWWfryW2CeqgH+hqf+Q0ziN0oxL6L5LU+5uAqKKlzbR5uycyMr59hBqUWhj9OGqmblswjw2ZTNWsJJVTPIBGg1HYHTzgX0Me7k1Hzi4YHuzu/Pwy1tVAwnhyg0WnTjXce2e1lnu/YkthwM0hiQpFD0edpUbPt9B0PSVIq2vAOb6nu1vSHz6loKHMwiPG56o6VN1fBYFIzka64b+NO2pkqy00+KPdJ3m18gegghmSC4xcwjqHxy7TxhiaPtXAPdAddyI1oT/QAM8gnCyN8mBmGCfkTRjOXItwQ6YrPPr5O96MMDe0LMCC633UtS6md8ONmYM/mqdMcy3kLINffPhbA7s/F9iT/Z/ic8mykqR7EYR7ckMj94Rt9Zb2FWApcwgilPKOPVTS+xUJQP0G0Y6/Fc=",id);
                    var plvwfsDKHuPrCF_query;
                    plvwfsDKHuPrCF_query=qCompressed(1.0,"&34b$eJx9ktGWmjAQhl8mvdRDIiheRgjK2QqY4LbuDSdAVugCYSG4a5++QXu2HtvuXSYz+f5/JvNlZYHdILrz1mIpyEVXnkTudbLGyDG2cwYRyMue12l5HLgqZeNyxTHcor8z8bkVDM5ASP21H+CviUsiErgkcA5sCWRXHsuGVz22NdhiHIhGleo8vlpxQD4CZgLirol2U5S9kt310gYOJTj2w0AnZCu6i6SfrxDwcwwZhNM58Mp1G6Boh7/x7zLbJ8Zb2Ymw1eqvY4sXUA7YA4mdTUKC2I8PTID+RaisuBrwc5Zp0P7NGHBo/Nh4kqdSKVmPnqlF53RBbbqkKc1oTgWbwNl0BpRsP8mboBLP6pMCC+jZFHcVTnbtaiKAF1ruuudvTdBYQ3RIFr/fZtMJNMFul5bktS5yy3u6E4H2h4rQtXqG/5BAF4nI3BWcxI/HtX+qhwRaNxpzkPtZ0BfGS7+xN/9n1Ngsnpi3fXRjsX+4YYBanhrDd8OfXqWo5Sz0H3vYISOCLUDZM8U75f2hLYFns6aybTeOrPq5iDRMtuRddUMuaDZuA46SETEuKYXjQlJEZ9TEOjIoRBSaFOozpzDTbpF9sYuWNyITlAJvXqldjZVbHXB8oFfPKLvrb4LEdKFNpVJWgjeyXV0P2skS+EFMKCNO/AuH7wPV",id);
                    annotation { "Feature Name" : "Fillet 15" }
                    fillet(context, id + "Fhn2RSDf2QHadxw_15", { "filletType" : FilletType.EDGE, "entities" : qUnion([zYlJkouGBznTXD_query, VfehCqSMbetkiO_query, JlpYcnPNxIxNjN_query, yIctmvYYzohdmG_query, plvwfsDKHuPrCF_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : false, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.Fhn2RSDf2QHadxw_15(id));
        features.FU2MkCnnScyQ0tG_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var hbelyGrKinaatp_query;
                    hbelyGrKinaatp_query=qCompressed(1.0,"&6dc$eJyNlFuXojgQx79M9mXPkUNCAH3kEpRpbxPQ1n7xBAhKj1yEaLf96Seg7bg7bs8+JZBU1b9+VZW/bB18P/L6PDGCCCS8zk488eoyd9SJHkAEkqxheZRtj0xkZeEywSw4QVS1YHtDrppcTapev5BcW0/RnhfJxVN30wygeu+eJFvefProYjHAC5GJc3iuuM0AuX0EGBB3SKTTXdaIsr787AOHEiv0Z1N5UFa87vT5iY2An1gwgFAxFajoitwYwFvlJ7Xpr9/Frkn8w8a8Svk75/WWe2S2en3/Pgqfj4Nv+2ID37Kaz6pgAA4tmi5eAoInEjqjDZmGfrgOOGh+cBHvLjr9JIgVDYzGPCvXH3jyns5EWVFMdWpQk/adSErqxUovUXpc6aVKD6qKCbK8qrNC0CgwgT+ZU38aUtjy/Z18JwJqYEb9oT+1xhuXzMnUJVNnLXWWdbbNCraXSGn6GVY6zZpAsFp4DxRILgPgqYfRaI9LzY1O4ULfwLIi76I+Jlxqkoit+ebK/lpQvxDlw4J6LJYFxb8K+it5ymhEY5oEPWjIWkSlEGV+dwyhPIeIQu2P1hjseSp+t/2joQ4kod0DywtvCnUKDQpNC1OEJUJkUsQodgzZfZ7lkM4IRl5rmNzYdCf/XeQL4pVhn/vfRJmeDDvnLWJnx/KU19INA/ZYVrGD3E4ORRe4VLufja9D9CAEngOX8Mn9mL154+EKbeA1dXkTGWDs2TbO58WZpOOvelJD0tkAPOQCqRbdbDsQD7UgqaWCYTkYLaqnjPw4PHVaIKcIdikZVKNaSiHFSLrT1Gs1MO5oBM9kHv4PrD2UAi91nXzE1De3yF61YRdHM762M9uC7LTX+nAUVERZ3Nc3KCrLPWdFWdmXjVSigwmhQ3KFcHns8LUd7Jm7vouQKlLKKDstdvq2v0xGEyvKmeBOWRQ8ls/VrOr8uYvJZC1xtjNMViGh/5zh28zGICsawYqYT1kuJx7Au0y4lF9WcyYEr1uZGDiz+fpBi0B0aYvcwruXwJss3ZAvZCn0u75gYD6OPpYFXjavyPrX7Bjo8yYY2sESuUf1+fll2iEwwJLQkKzuMeP42jryMZKvGKEBccI23RSEdEEeZHqntG2aZjg2+AL5bzwiMe6U3vqhnY6bmR5RPb4zxrKiw12kvgya4hj3G1pvZMfKS+lPbwUHow==",id);
                    var UnzWVYMxGzHVya_query;
                    UnzWVYMxGzHVya_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA2M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5R0A1M2Sb$derivedFromA1C0M5R4A2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S12.6$FmA4hZSFMVDTeUK_15wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$PLbzVn4Vsj2ArightC0M5R5R6R7R8R9RbRcRdReSc$movn0IDOzFltR5C7S6$VERTEXR7R8R9CcA1S-d.7$imprintRcS9$INTERSECTR1Sf$TRUE_DEPENDENCYR5R6R7R8R9CcA1S12.9$FsGL6eU2IwebEc4_15opExtrudeRcSa$SWEPT_EDGEM2R4R21R1R1aR5R6R7R8S7$isStartFR9CcA1S12.-1d$F8Snl88DTP5mfhP_15RcS8$CAP_EDGE",id);
                    var nEFGLRmpkwqOmQ_query;
                    nEFGLRmpkwqOmQ_query=qCompressed(1.0,"&6a3$eJyNlNuWmjAUhl8mvelaskg46SWHoHREbUBHe+MKEJSpHITojPP0DXiobe20NwIme+ff3793Plka+Hpg9cnXAohAkjU0j7LNgfKsLBzKqQl9FEQgYXV2ZIlbl7kJbdnXCDQV8TTI9QuJpy52RjtWJHc7jQDK9+E42bDmmqP9DShgBc/4KTxVzKIA3z4CFWBniEXSbdbwsj7/2Qc2wWboTSdioaxY3Wn1EgsBLzFhAKFkSFDSJPGiA3eZH+Wmv3rj2ybx9mvjIuVzzuoNc/F0+fL2dRQ+HwZfdsUavmY1m1bBAOxbKN15CQiecGiP1ngSeuEqYKD5zni8Pev0kiCWFDAas6xcvav+WzrlZUVUohGdGKRvR0JSL5Z6idRjUi+VelCWDJDlVZ0VnESBATx/RrxJSOSO9R8udCKgAqbEG3oTc7x28AxPHDyxV0JnWWebrKA7gZSk12NF0qwJOK25+0CB4DIArrwfjXZqqTjRMZxra1hW+I3Xh4QJTQKxOVtf2F8M9QpePjTUpbEwVP1p6M/iCSURiUkS9KAuvIhKzsv8bhlCsQ4Rgco/o1WwYyn/M/afgRoQhLYPIs+8CRThOoGGqRKkCoTIIIgS1dZF97mmjbsgGLltYHJj06383eQz4qVunfpfeJkedStnLWJ7S/OU1SINBdZYuNhBbieHoDNcotzPxsdH9CAErg0X8Ml5n7664+ESreGldLET6WDsWpaaz4oTTscf9aSCRLIBeMgFEiW6xXYgHmpBQksFw3IwmldPGf6+f+q0QEYQ7ErSiUKUlMhERSKdIl/cUNWORvCMZ+F/YO2hFLipY+cjKr86RfaiDLtzFP3jOKM1ZKu81PsDJzzK4r62RlFZ7hgtyso6vwglGvAxGeIrhE65emkHa+qs7k5IJSFllB3nW23TXyQj34xyypldFgWLxXU1rbp8ztz3VwJnO8N4GWLy6wzfZjYGWdFwWsRsQnMx8QDeVcKE/LKaUc5Z3cpUgT2drR60CETntshNdfstcP2FE7K5sEK76wsKZuPofVGoi+YFmb/Njo6uO8HQChbIOcjPz98mHQIdLDAJ8fIesxpfWkdcRuIWwyTAdtiWm4KQzPGDSu+Utk3TDMc6myPvlUU4Vjult35op+MHpVH3Qw==",id);
                    var mjgYkrVKfeYEpr_query;
                    mjgYkrVKfeYEpr_query=qCompressed(1.0,"&27e$eJxlkcFymzAQhl9me4zHooDxEYNwmdiYrmS3zsUjQAlqjaBCTuo8fWW7TdrpSSOt9tP3rz4sAvh8kua8DhnxoFGj6Cr1dBJW9ToVVsTe2vu/ws+DZOQjbDBf5kW8OqS0pEVKi2TP5tAb9aS0OI4xSabrAKcxcZAKGmnUs2wy03e/K37sXVYmQGqr7PnCXQigbxvmA02X1DW3arS9uR1GkCCNeb4pXKEfpLlK5c3Cg7yJifOdhJB1sd8+sGy9S7nc3h9I8KKM3AxO8Mcl8ZXUALunPPl0oAXP+Z5JGL9LW7c3g7xh9SSAclW97rS/G795sYvW2qt7gCHOMMI5Vlhjg5LV0PXPepqnm9fsaDFIZiyEHUVOv95uJrWTu2smM1DdYJS2WDubvOAUGU04EvYIHLf0r3G+P3NtdsnmkI3LVSi3Xv4iK1r7Llk/0J/WnBrpgALYF1ryw2Vua8+N+DLqEH30pn9gzlTp0Qpdy0J07ieB/MNfttX0YT7qUx2NaA4k7IdSWCuNdnwfkk25R4JEvPFcoJFZYWz2zrkjDWQR08coSnkZdI9t6UwdwP1eXF71fgHfi8oF",id);
                    annotation { "Feature Name" : "Fillet 16" }
                    fillet(context, id + "FU2MkCnnScyQ0tG_15", { "filletType" : FilletType.EDGE, "entities" : qUnion([hbelyGrKinaatp_query, UnzWVYMxGzHVya_query, nEFGLRmpkwqOmQ_query, mjgYkrVKfeYEpr_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.FU2MkCnnScyQ0tG_15(id));
        features.Fk1sO5PP6t8oLpA_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var aXNIWAGOaIrNhk_query;
                    aXNIWAGOaIrNhk_query=qCompressed(1.0,"&277$eJxlkcFymzAQQH9me0zGooDxEYNwGceYruSkzsUjQIk1NQIL2an79RV2m7TTk0ba3ae3u5/mAXw9SXNZhYx40KhBtJV6PQmrOp0KK2Jv5f0f4ZdeMvIZ1pgv8iJ+2KW0pEVKi2TLZtAZ9aq0OAwxSSarACcxcZAKGmnUWTaZ6drfET/2xpMJkNoqexm5cwH0/cJ8oOmCuuK9Gmxnbo8RJEhjnq8LF+h6aa5SeTP3IG9i4nzvQ8ja2N8/s2z1mHK5We5I8KaMXPdO8Dh2fCU1wJaUJ192tOA53zIJw3dp6/3NIG9YDcen5Ul707OfdcerdIAhTjHCGVZYY4PSJbXdWU/ydP0zO1gMkikL4ZEip99umUntrO6a+ymotjdKW6ydRl5wiowmHAl7AY4b+tccP765FruWZpANi4dQbrz8TVa09l1LXU9/WHNqpAMKYE+05LtxYCvPzXaccYg+epM/MGeq9GCFrmUhWrdCIP/wF/tq8jwb9KmOBjQ7EnZ9KayVRju+D8m63CJBIt55rqGBWWFs9sG5IxVkEdOHKEp5GbQv+9KZOoBbW1xe9X4BBFjHmw==",id);
                    var DBjPZFYEmkUZNx_query;
                    DBjPZFYEmkUZNx_query=qCompressed(1.0,"&6d8$eJyNlNuWojoQhl8m+2avJYuEk15yCMoo6gQ89Y2LQ1B6hCBEu52nn4C2497j9MxVAklV/fVVVf6xNPD1ROuLrwcxSGmdn2nq1qywZV8LIAJp3kRFnO9OEc9Z6UQ8MqGPiGzC9oZYFbEaRL59IbG2nuIDLdOrp+6mEUD50T1Od7T58NHFigAtec4v4aWiVgTw/SNQAXaGWDjd5w1n9fVnH9gEm6E3m4oDVtG60+elFgJeasIAQsmQoKRJYqMDd12c5aa/eef7JvWOW+Mm5d+C1jvq4tn69f3rKFydBl8O5Ra+5TWdVcEAHFs0XbwUBGMc2qMtnoZeuAkoaL5RnuyvOr00SCQFjCY0Z5vvqv+ezTiriEo0ohOD9O1YSOolUi+VelTqZVIPypIB8qKq85KTODCA58+JNw0JbPn+Sr4TARUwI97Qm5qTrYPneOrgqb0ROlmd7/IyOgikJPsIK5zmTcCjmrtPFAguA+DKx9HooDLFic/hQttCVuF3Xp9SKjQJxOZ8e2N/K6hXcva0oG6UiIKqPwv6M3kSkZgkJA16UBe1iBnnrHg4hlCcQ0Sg8kdrFRxoxn+1/aOhBgSh/RPLK28CNQJ1Ag1TJUgVCJFBUERUWxfd55o27oxg7LaG6Z1Nd/L7Il8Rr3Xr0v/CWXbWrYK2iO19VGS0Fm4iYE1EFTvI7eQQdIVLlMfZ+DxED0Lg2nAJx8732Zs7Ga7RFt5SFzeRDiauZanFvLzgbPJZTypIOBuAp1wgUeK7bQfiqRYktFQwZIPRohrn+Ntx3GmBlCDYpaQThSgZgURFwp0i36qhqh2NYIXn4V9g7aEMuJljF6NIfnPK/FUZdnEU/XM7oy3IXnmtjydOeJwnfW2LYsYONCpZZV03QokGfEyG+Abh+tipt3awZs7mIUImCSmj/LzYa7v+Mh35ZlxEnNqsLGkinqtZ1flzFr6/ETjbGcbrEJP/zvB9ZhOQlw2PyoROo0JMPIAPmVAhn1XziHNatzJVYM/mmyctAtG1LQpT3b8Err90QroQpdA++gIcV+NTiYyz6rLj/+ZGR/dbQytYIuckr1Yv0y59HSwxCfH6EbGa3NpGPETiBcMkwHbYppqBkCzwkywfVLYN0wwnOl0g743GOFE7lfdeaCfjbqbFREsejFVRzeE+ll8GTXlK+g2pt6JbxaXsB5ZCBs4=",id);
                    var IEgQiaphgiuGZI_query;
                    IEgQiaphgiuGZI_query=qCompressed(1.0,"&69f$eJyNlNu2ojgQhl8mczNrySLhpJccgtCK2gFPfePiEJTdQhCje9tP3wEP7Uw7u+dGwKQqf31/Vf6yNPD1RJtLoIUQgaw4xmVSbE8xL1jlxDw2YYDCBGS0Kc40cxtWmtCWA41AUxFPg9y/kHjqYmeyp1X2tNMIofwcjrMtPd5ztL9hDGjFC36JLjW1YoAfH6EKsDPEIumuOHLWXP/sA5tgM/KnE7HAatp0Wv3MQsDPTBhCKBkSlDRJvOjAXZVn+dhff/DdMfMPG+Mm5e+SNlvq4unq7eOrFy1Pgy/7agPfi4ZO63AADi2U7rwMhCMc2d4GTyI/WocUHL9Tnu6uOv0sTCUFeGNasPUPNfjIp5zVRCUa0YlB+nYiJPVSqZdJPSr1cqkHZckARVk3RcVJEhrAD2bEn0RE7lj/5kInAipgSvyhPzHHGwfP8MTBE3stdLKm2BZVvBdISX4/ViQtjiGPG+6+UCC4DIArHzxvrzLFSc7RXNtAVuMP3pwyKjQJxOZsc2N/M9SvOHtpqBunwlD1l6G/iicxSUhKsrAHdeFFwjhn5dMyhGIdIgKVP0arYE9z/nvsHwM1IAjtXkReeRMownUCDVMlSBUIkUFQTFRbF93nmjbugmDitoHZg0238t8mXxGvdOvS/8JZftatkraI7V1c5rQRaWJgjYWLHeR2cgi6wiXK82x8fkQPQuDacAFHzo/puzsertAG3koXO5EOxq5lqeWsuuB8/FlPKkgkG4CXXCBRkkdsB+KlFiS01DBiA29ejwr8/TDqtEBKEOxK0olClJzIREUinSLf3FDVjka4xLPof2DtoRy4uWOXXiy/O1Xxpgy7cxT98zijNWSnvDWHEyc8KdK+tkEJY3saV6y2ri9CiQYCTIb4DqFTrt7awZo666cTcklI8YrzfKdt+4vMC8ykjDm1WVXRVFxX07rL58yDYC1wtjOMVxEm/5zhx8ymoKiOPK5SOolLMfEAPlVChXxWz2LOadPKVIE9na1ftAhE17YoTXX3LXSDhRPRubBCu/cFOCxHpwoZZ9Vlh3/NjY4eu4ZWuEDOSV4uv0268nWwwCTCq2fEanprG3ERiRsMkxDbUVtqDiIyxy+qfFLZNsxxONbpHPnvNMGp2ql89EI7GT8B/M32bg==",id);
                    var QXdhdbDFilboMW_query;
                    QXdhdbDFilboMW_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA2M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5R0A1M2Sb$derivedFromA1C0M5R4A2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S12.6$FmA4hZSFMVDTeUK_15wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qWKun27v4FoqC0M5R5R6R7R8R9RbRcRdReSc$movn0IDOzFltR5C7S6$VERTEXR7R8R9CcA1S-d.7$imprintRcS9$INTERSECTR1Sf$TRUE_DEPENDENCYR5R6R7R8R9CcA1S12.9$FsGL6eU2IwebEc4_15opExtrudeRcSa$SWEPT_EDGEM2R4R21R1R1aR5R6R7R8S7$isStartFR9CcA1S12.-1b$F8Snl88DTP5mfhP_15RcS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Fillet 18" }
                    fillet(context, id + "Fk1sO5PP6t8oLpA_15", { "filletType" : FilletType.EDGE, "entities" : qUnion([aXNIWAGOaIrNhk_query, DBjPZFYEmkUZNx_query, IEgQiaphgiuGZI_query, QXdhdbDFilboMW_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.Fk1sO5PP6t8oLpA_15(id));
        features.F6nVQpazwFRYVzs_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF6nVQpazwFRYVzs_15 = {};
                    {
                    }
                    var RzXjLTwikWGzAH_query;
                    RzXjLTwikWGzAH_query=qCompressed(1.0,"&591$eJx9U113ojAU/DPZRz0kEMVH1ICcKuANbj9eOAHSSquAgOt2f/0GrcrabR/0hOTeuTOTyY8xRcu9rN4XlMcolVX2S6Z2VWwtfaItBhwTlGa12MbZy140WZFPRSMsvCCfT8L3UnKsIx9cx/WseTRlAfOmzJs88hEqquwly8WmtqgCplwgmTdZ8952jQVilw9uIDZ1mGKzzuqmqE6bJpoAs0LX99RBUcrqONJNxwS5qYU5xv0BsjOn9EiwtO7FQ5GsIu2QVdIv1fRdK/EIlCJ+x8LJLGJe6IaPXKL6TTbJ+kTATXmigFYHbW/52uvMLkRcNE2xbTkDhQEMwYQRxJBACpL3sN7XUVOU35wbaCOfm28KKFLerG8qJslJVU8i26dTpxaH3MvpPniMhh+9Sb+HDbRcxhnbbdcptZ+ATobKP9uasBaFD1FW80ZUTXgGJP0RsncrvszMh3T3JGKwImwUJfvdVPtUQtI6bQVRC3EkhC2yIEBAB8MaANYAE8AGYLUWN5qweRElFTUTqUbNwm2OQDv+YwsDGV5a8LPiBQRfprYX3xa1E9VW6Af+3Hce1fIYlkzWFvnEyuiyuo5UOYk3Mk8/4ozPBC59uBVxpWJ3PCc6soeHV8979ZiIX8PVXaQpbWR0BXXzpriCApEKCssrFuhG20E+36iJ7Nne8Ld/MF15Ts3cCBelnW02slFGCDSeq1dzsoLwZxTCinWe0nXMh3MC8XsWhN0b62j8X6jIMVSBsVwLFv58cdxf232EaSdVJkrdxKvX2ls9M2edkReA1qFmdCDlW+IahG/f704Ihn4zraeb/aEKXVwUGynyohyfFoo5RTyYu6GiamhfzTB5vjHNaRjQ7fM6OM84Z0CFqZsxIOKinsRAknNaAKe3vl1RvnQLjME50PpAuSJQF8RIb+QC1dUONW71ABXnyn8k9nT1SnShfjE6urFg4LC/5r2irQ==",id);
                    annotation { "Feature Name" : "Sketch 17" }
                    var sketch = newSketch(context, id + "F6nVQpazwFRYVzs_15", { "sketchPlane" : qUnion([RzXjLTwikWGzAH_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skSetInitialGuess(sketch, initialGuessF6nVQpazwFRYVzs_15);
                    skSolve(sketch);
                }
            };
        try(features.F6nVQpazwFRYVzs_15(id));
        features.Felqk83hRmhJMO4_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFelqk83hRmhJMO4_15 = { "fQCgeXi0q3jA.bottom" : [-1.1012626851868858E-4, 0.018822628036639165, 1.0, 0.0, -0.010249831304878766, 0.009750168695121235], "fQCgeXi0q3jA.top" : [-1.1012626851868851E-4, 0.018422628036639167, 1.0, 0.0, -0.010249831304878766, 0.009750168695121235], "fQCgeXi0q3jA.left" : [-0.010359957573397454, 0.01796124834858385, 6.123233995736766E-17, -1.0, -8.613796880553165E-4, -4.613796880553189E-4], "fQCgeXi0q3jA.right" : [0.009640042426602546, 0.01796124834858385, 6.123233995736766E-17, -1.0, -8.613796880553165E-4, -4.613796880553189E-4] };
                    {
                    }
                    var kTVkZdsDYZuYZF_query;
                    kTVkZdsDYZuYZF_query=qCompressed(1.0,"&b27$eJytVdtyokoU/Zk+j0nRzdVHVEAqirhBE/NiNRdHjAICjpN8/TQXFdFMzTl1HlLR7t37stbay3/6Ipodw+xzIjqYoCDK6d6LfhxpESXxkBZUxRNyf+N+pqGjIHdqT8dTY8k+hnERFVGYq5JKBhzL5qEgzKKfYaBnyZ6dSOzE24VxUJ+ouDwDTiUTAtjBPJqCaZiWOl4NNVuzhpo1WDo9lGTRjyimO5a4SkvrSp9lB32KtMsXR0Da0NBYlU2UF0n22fQ4AE11zanFLpI0zKr2zaBPkBmorC5+lpAeGalF7Jn6St8Sf77iTlEWTlNW/VBCUyUKkPOiuYPRSrNc0106Ico/wsLf1A2YgeOzRPMTd1Sn3HakJ9RLiqIaXAQFekDBAx9CWAPmAGPnCUvPPCqS9I8RAtqF6+KPISJiCG06MYN1PdsTxkifikMjp6fYisWjvVzJl+c+u5fRbOZF2mG/CUT9vVMJe9dSpMzmIcaW0HAnNAxiIPj8yJFRlDsFzQr33AV57iH9MHdmkfIWHN6pB+oKC0mq/SqyY8CGKUlS7VXJXpmt1AMQ4GsdnRUCEsiqAJgHLAKWAfdanYgXNeFLLGYhl1EIr7dAIYxy+bS1rK2lUW/rzl9WHBuUtCRqxkVyTQqEpRpQJjFdHWjXjECu7Vc3dwQoSB8dhen+C4tzy8g1c4WTVI92u7BgLynqj5nU69Gxs0YuzLWW/lk+nm+4IGL1wHnVbLcq1qDTmviRBkitAVuYbajmLn4Y5s/9ccUwbIuA7arpW/mG+8hHyqhV9ZKjhKzonUj64ZsCcfafL3UOft0p+MQrzzJj3EuSXUjjJO3XH1jzInLssemybnn/ETNNGcWJd4oydG1xv97YdRkiAY+bAQWVvyNbbAsDcHAdgfBuAx7wQg0ZiEIbWFGq5jiLjYm5rXEg8iNRguh1ybnm+JYSEMh1oXiJIR+gdhqh14EUhDU7EbkzZt2mu1Q98eHzE0/Zn4cqxCcaGHeyLIFeM9fbz6LgkA7syZty0Bs+e/fBMtKleDFL6ddJh+XiK2eh0T7NorjUsIzMiQ2m5Q5xA45wu5Mgebds181XlIJMWsPKQqcDkEuzkhWQ6YPcDV23RsB3Aq5ckEYg1+zV9p5XqtpB1hEvPbDREq6jJULflwPHAmPBr3DV6yPbETvjlmXYuI9C5ceh5z6Y5UhooYGrvTUt8wpr2W9so7m52adGi4rQRfeG+k1MwBmuyWxEg1+ne+ofA1/tHoj+v3KevSps3h19shi64fzlxnmQ0XcWZHjkXl/fre9cJzfGUjgn5in0NF84u06znLR3ecbSRXFe0NgPLboPHYzwzS+QsfG4914eH30lh2yFpSS1aVGEWWlNAhpM7eWDCdge6YT7yKKNhrn+brug7CV70ENM8Ro42sD9G9TI+f9foAcU35hzgOyx97WIhUW+JWrbBKjStQuv9BePv/vhlLr+6CmXrWF9gVc6Zo+/zdIVVrW2itA6kUp3krn/gEBJntdyNEqBViMF7D0Nvx8JfO6mc9/73ztvQ9yc/gb0YELE",id);
                    annotation { "Feature Name" : "Sketch 18" }
                    var sketch = newSketch(context, id + "Felqk83hRmhJMO4_15", { "sketchPlane" : qUnion([kTVkZdsDYZuYZF_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "fQCgeXi0q3jA.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "fQCgeXi0q3jA.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "fQCgeXi0q3jA.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "fQCgeXi0q3jA.right", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.top", "localSecond" : "fQCgeXi0q3jA.left" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.bottom", "localSecond" : "fQCgeXi0q3jA.top" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.left", "localSecond" : "fQCgeXi0q3jA.right" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.top" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.bottom.start", "localSecond" : "fQCgeXi0q3jA.left.start" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.bottom.end", "localSecond" : "fQCgeXi0q3jA.right.start" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.top.start", "localSecond" : "fQCgeXi0q3jA.left.end" });
                    }
                    {
                        skConstraint(sketch, "fQCgeXi0q3jA.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.top.end", "localSecond" : "fQCgeXi0q3jA.right.end" });
                    }
                    {
                        skConstraint(sketch, "Syvdumucu756", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 1.1479366572545364, "labelDistance" : -0.008278778117194144 * meter });
                    }
                    {
                        skConstraint(sketch, "y69QTnmWK9zo", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "fQCgeXi0q3jA.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5006004645474882, "labelDistance" : -0.013615561545454648 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFelqk83hRmhJMO4_15);
                    skSolve(sketch);
                }
            };
        try(features.Felqk83hRmhJMO4_15(id));
        features.FsRsKhaB9vEqZgh_15 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var cPInQXMIDAgwhO_query;
                    cPInQXMIDAgwhO_query = qSketchRegion(id + "Felqk83hRmhJMO4_15", true);
                    var EpsRczBMjyMSxF_query;
                    EpsRczBMjyMSxF_query=qCompressed(1.0,"&1ff$eJx9UdluwjAQ/JntIxEJCdDHHA5ELTnsII6XyIldcAtxDkeUv28CVVW1Eo+7szM7O/vkWJB0vLmuLKIbwERLz7k4dFQJWXpUUVtfGf+R9Fpxok8gwsEiCO3XzEMxCj0UujvyDLIRB1HSU2tb7rgXpsBLJdR1YDkU0E9BTEDeApEcjqJVsrk35+BiZKdBFPaArHhzWxkwx4CA2TrRdW0KvlhUoREn9oZuZbHOxhfR8Kjqt9fDOTchBuQFpe4yQ2EapDvCof3gqjjeDQSMFL3Q+jLu7Gj8vvQlzaVS8jx4xia28BTP8BxTnOMCMzLSDW0CSlYPcBNO/E09GLCgz+b4Z8LN71eNGPiR5S1aeinD0uriXTb75hbaqI87SXKB6vORWf4em+60z8+JvN1vFUN7Br9ek0TMt6ze0xzbmW7KCn2qpmMc5/03yAbFaTYwvwA6T6MS",id);
                    annotation { "Feature Name" : "Extrude 19" }
                    extrude(context, id + "FsRsKhaB9vEqZgh_15", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([cPInQXMIDAgwhO_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([EpsRczBMjyMSxF_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FsRsKhaB9vEqZgh_15(id));
        features.FUyl9yVLZyMvHc1_16 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qJSfciiwULUOYU_query;
                    qJSfciiwULUOYU_query=qCompressed(1.0,"&1bd$eJx9UNtSwjAQ/Zn1UYfSFuGxl4ARaXHTGcWXTkpDE7mkl6Dy96Z0xhdneNw9Z89l70IfXs+ivax85oyhVB0/Fqo6c6P0KeaGB85q/B/JLrVgjgsp0gVNgpc8JmuSxCSJNmwGulWVOvFDF3jRyApzECejzKW/CjmQv4F5QOIFYQVI1RndDsspREiCjKaJBXQt2qslLcMx0DJwbJqHCczFodlPXYlH+bxKvdzxv1Ur0traN32fq1IJbEmy6CknSUazDRPQ7YXZyiEBLdnWKu1eo0q8q1HjfgaFNkYf+9DooY8TfMQpcixwiyW7t8YuGF3fwD04iJ25QfDBPkca9KKJbR+m8WYgRcXQbAbzDrul5OHsizQflbTNdE1+THsuBRb2l+yNrLO8v/wF+vePqg==",id);
                    var FUzVTSrDkmtdqA_query;
                    FUzVTSrDkmtdqA_query=qCompressed(1.0,"&2c0$eJx9Ul1z2jAQ/DPXxzCWsYE8CiODJ8HAyZ58vHhkJIIoIGOLUvrrK0xC08lMHnV7u3u3uh/DEBZHVZ+nISc+SN2IXanfjsJqsx8JK6g/9b8i2blSnHRhhsk4SeljMWJzlo5YGr3wezC1ftN7sW1oEHlOWIDaW23PF9ZQALs9eABsNGa8hLVurKmvxQFEyGiWzFIHmErVrWUihz4kkhJOSKcHsR5XqT9f0CfxbJZ54Z10rWaVcz9c1mmFJPAHlkWTgqVZkr1wBc1PZZfr6wCJ5EsnlJ+8I515m0lsRGmsNbvLzBhgiD3s4wAFlrhEye+I3+mCNdU3eABbtbLfNITgsllbl2kJUtX6l5JxbXaUOE7P1cqt2svPNfQomfpI0McuJUjIhzDvg264FbWNcRCV11zuIe6fNmm6SZkoN1n+UHimYr9tfZQKy0uydF68R/5uleyt+WeFpI9B1HMfE9OItQsQ6QyQrG78Frmt92E9gHhyDGa7PyTM03HDkoKYKtbbrbKOKWD46A6k9UbCV5Bhzj5djdPz/xP0O3dkBfEh5ws9eJaHV1EiLUjQavEnNs/aOf4C1e7cXw==",id);
                    annotation { "Feature Name" : "Linear pattern 1" }
                    linearPattern(context, id + "FUyl9yVLZyMvHc1_16", { "patternType" : PatternType.PART, "operationType" : NewBodyOperationType.NEW, "entities" : qUnion([qJSfciiwULUOYU_query]), "faces" : qUnion([]), "instanceFunction" : try(featureList({})), "directionOne" : qUnion([FUzVTSrDkmtdqA_query]), "distance" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "instanceCount" : { 'value' : try(roundWithinTolerance(20)), 'expression' : "20" }.value, "oppositeDirection" : true, "isCentered" : false, "hasSecondDir" : false, "directionTwo" : qUnion([]), "distanceTwo" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "instanceCountTwo" : { 'value' : try(roundWithinTolerance(1)), 'expression' : "1" }.value, "oppositeDirectionTwo" : false, "isCenteredTwo" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "fullFeaturePattern" : false, "skipInstances" : false, "skippedInstances" : [], "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FUyl9yVLZyMvHc1_16(id));
        features.F2DDGtlGBW1Mrvi_16 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var sDnCFfljBsGUCZ_query;
                    sDnCFfljBsGUCZ_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DEj4n+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/9Fq6e",id);
                    var JANBwCRTZzPxdB_query;
                    JANBwCRTZzPxdB_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQz8Vnzqd37//PDWp6dFhUo0Ue2SGSN0YxVdiPLl6htUNK5r",id);
                    var qDGivUnLzAygpe_query;
                    qDGivUnLzAygpe_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQz4vxSf+p3fPz+89elpUaESTVS7ZMYI3VhFF6J8ufoGVGWubA==",id);
                    var nygaQuhJSALDPO_query;
                    nygaQuhJSALDPO_query=qCompressed(1.0,"&21c$eJx9UF1zmzAQ/DPXx2YsA4555ENOaAI4EmnrvDAyuhg1NsJCdsK/j2xmOtPpTB7v9nZvd7/FATyd0Iz5gm9BolFnlCujD8ksDziZg1SDOGzV7iSs0l0qrIhIPv8fqcYeOfGgZNldVkSPdUrXtEhpkWx4CNqonerEfoj8q7AA7Kyy44UVC6B/B+4DTe+o89KqwWozLZeQMBpVWVk4QPdori8zGc8hkxFxbm4WsML98W3ptezQ/shLvybBuzJY9u798ZLwqiSBP9Aqua9pUWXVhiMMb2ibdnKQSd44pdenZIe/1ezo/Ym22tqpDRawBbtlSxayLWuYZMi/E+/GA6v7L3Af9vhqvzgIwJXTWhYkty59XKab6ShppmQhrAY2PLQiDs/0+LJrXTLd0w9rThJZ47rkv+i6qq/MgBFxofMGVDdY0TVYiAPyOZDZP5LP4z4cfz6+jPn5viE1Weh+LaxF0zlJH5JyvfkE+12ulQ==",id);
                    var cAOZsLGIIXegYv_query;
                    cAOZsLGIIXegYv_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DAj5T/Jp3IXj88PbmJ/uGlKTue5Xwlo0nZP0ISlX60/7jq6W",id);
                    var CAqciKqpoGcRQX_query;
                    CAqciKqpoGcRQX_query=qCompressed(1.0,"&21c$eJx9UMtu2zAQ/JntsUGoh2Md9aATNZHkkGpa5yLQ4sZiY4syRbvV35e2gAJFgBx3Z2d2Zr4kITyf0EzFgm9BolFnlCujD+ltEXLigVSjOGzV7iSs0n0mrIhJ4X1E6mlATnyoWH6fl/FTk9E1LTNaphsegTZqp3qxH+PgKiwAe6vsdGElAui/gQdAs3vqvHRqtNrMyyWkjMZ1XpUO0AOa68tcJh7kMibOzc0CVrg/vi/9jh26b0UVNCT8rQxWg3t/vCS8Kkngj7ROHxpa1nm94QjjO9q2mx3kkrdO6e053eFPdXv0f8Vbbe3cBgvZgt2xJYvYlrVMMuRfiX/jg9XDJ3gAe3yznxyE4MrpLAvTO5c+qbLNfJS2c7IIViMbHzuRRGd6fN11Lpke6B9rThJZ67rkP+i6bq7MkBFxofMWVD9a0bdYigNyD4j3n+T3aR9NL0+vU3F+aElDFnpYC2vR9E4ygLRab/4C+7+ulw==",id);
                    var XTyRKwcGHMHUBr_query;
                    XTyRKwcGHMHUBr_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DIj3n+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/78K6Y",id);
                    var MOqsQcjHdlIkDp_query;
                    MOqsQcjHdlIkDp_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DIj/n+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/8Ia6Z",id);
                    var tNtAbILcbBSnyw_query;
                    tNtAbILcbBSnyw_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DEjwn+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/8Uq6a",id);
                    var BcKtKWMXMZrUuK_query;
                    BcKtKWMXMZrUuK_query=qCompressed(1.0,"&21c$eJx9UMtu2zAQ/JntsUFoPWId9aATNZHkkGpa5yLQ4sZiY4syRbvV35e2gAJFgBx3Z2d2Zr4kATyf0ExFyLcg0agzypXRh/S2CDhZgFSjOGzV7iSs0n0mrIhJsfiI1NOAnHhQsfw+L+OnJqNrWma0TDc8Am3UTvViP8b+VVgA9lbZ6cJKBNB/A/eBZvfUeenUaLWZl0tIGY3rvCodoAc015e5TBaQy5g4NzchrHB/fF96HTt034rKb0jwWxmsBvf+eEl4VZLAH2mdPjS0rPN6wxHGd7RtNzvIJW+d0ttzusOf6vbo/Yq32tq5DRawkN2xJYvYlrVMMuRfiXfjgdXDJ7gPe3yznxwE4MrpLAvSO5c+qbLNfJS2c7IIViMbHzuRRGd6fN11Lpke6B9rThJZ67rkP+i6bq7MgBFxofMWVD9a0bdYigPyBZDwP8nv0z6aXp5ep+L80JKGhHpYC2vR9E7Sh7Rab/4C/IOumw==",id);
                    var wOnJFxgoJVmGkF_query;
                    wOnJFxgoJVmGkF_query=qCompressed(1.0,"&21c$eJx9UF1zmzAQ/DPXx2YiA7Z55ENOaAI4EmnrvDAyuhg1NsJCdsK/j2xmOtPpTB7v9nZvd7/FATyd0Iz5nG9BolFnlCujD8ltHnAyA6kGcdiq3UlYpbtUWBGRfPY/Uo09cuJBybK7rIge65SuaZHSItnwELRRO9WJ/RD5V2EB2FllxwsrFkD/DtwHmt5R56VVg9VmWi4hYTSqsrJwgO7RXF9mMp5BJiPi3NzMYYX749vSa9mh/ZGXfk2Cd2Ww7N374yXhVUkCf6BVcl/TosqqDUcY3tA27eQgk7xxSq9PyQ5/q9uj9yfaamunNljA5mzBlixkW9YwyZB/J96NB1b3X+A+7PHVfnEQgCuntSxIFi59XKab6ShppmQhrAY2PLQiDs/0+LJrXTLd0w9rThJZ47rkv+i6qq/MgBFxofMGVDdY0TVYiAPyGZDFP5LP4z4cfz6+jPn5viE1met+LaxF0zlJH5JyvfkE/LSunA==",id);
                    var KgWkUTXOiErdVA_query;
                    KgWkUTXOiErdVA_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DMj/kk/jLhyfH97G/HTXkJrMdb8S1qLpnKQPSblafwL85a6d",id);
                    var PQDMxZuBHruTns_query;
                    PQDMxZuBHruTns_query=qCompressed(1.0,"&37b$eJx9UtFy2jAQ/JnrI4wlY0MehZGJ22Lg5EzqvniELYJbQK4tmqZf3zMkDJPO5MEe2be7d7u6T9MA1ifTvixCtYHKtPVvU8WtPQgWeYsAPXqHinGo6k4fNvXTSbvaHmfaacEW/P9K9tIYxXxYYjJPUvG1mMmVTGcyjXJ1B7atn+qj3nci7OWVBnN0tXvpWVMN8vqhRiBnc0kz7erO2fbycwIRSpEly5QKtjHtuWVSTTkklWCKsWEIcT1vUr5ai0f9zZYPhfdct2bZUPdfvdGzUAXqi8yi+0KmWZLlykD307hydxkgqVRJQg/P3kksvR/3sdUb65w9nCMJMMQxTvAON1hihUYNmD/0wdnmg/oI9mbrPgAEQNns3iGi8uJqYCBeBrN5p5+P6TE4rfJi/MothwM2gvV6U8tfh10VxN/fNWGTaxdD2AlgEI0p31hEsoeoMdSdcrp18VtDPryDONy79UG42T4XWY4FC2wj/7j2VBks+5sQq+IsESD3bqYdcH84Jv7G2r3RR9tMLwcijSBarvIzgW5jS1uWUa17XTUm+IIjRx9HIkTmIePIRsjorD+2pIGI3u3GkhhDvr1SOCNvyP3r5P1y3QjyPk1OOLWFDB/kzda+90fhDDilF/3Vn12Sl3q98xNJ8ZC2BvUoV1nxFu01ki1xxvRQ+KUKYCFxLv8BTLsNJQ==",id);
                    annotation { "Feature Name" : "Linear pattern 2" }
                    linearPattern(context, id + "F2DDGtlGBW1Mrvi_16", { "patternType" : PatternType.PART, "operationType" : NewBodyOperationType.NEW, "entities" : qUnion([sDnCFfljBsGUCZ_query, JANBwCRTZzPxdB_query, qDGivUnLzAygpe_query, nygaQuhJSALDPO_query, cAOZsLGIIXegYv_query, CAqciKqpoGcRQX_query, XTyRKwcGHMHUBr_query, MOqsQcjHdlIkDp_query, tNtAbILcbBSnyw_query, BcKtKWMXMZrUuK_query, wOnJFxgoJVmGkF_query, KgWkUTXOiErdVA_query]), "faces" : qUnion([]), "instanceFunction" : try(featureList({})), "directionOne" : qUnion([PQDMxZuBHruTns_query]), "distance" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "instanceCount" : { 'value' : try(roundWithinTolerance(2)), 'expression' : "2" }.value, "oppositeDirection" : false, "isCentered" : false, "hasSecondDir" : false, "directionTwo" : qUnion([]), "distanceTwo" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "instanceCountTwo" : { 'value' : try(roundWithinTolerance(1)), 'expression' : "1" }.value, "oppositeDirectionTwo" : false, "isCenteredTwo" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "fullFeaturePattern" : false, "skipInstances" : false, "skippedInstances" : [], "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F2DDGtlGBW1Mrvi_16(id));
        features.Fd5cy9OajYF5baB_16 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var HZryXDwiFpOxFn_query;
                    HZryXDwiFpOxFn_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DEj4n+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/9Fq6e",id);
                    var dRFOtJCEWKPJxZ_query;
                    dRFOtJCEWKPJxZ_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQz8Vnzqd37//PDWp6dFhUo0Ue2SGSN0YxVdiPLl6htUNK5r",id);
                    var disQbKdudGqfuy_query;
                    disQbKdudGqfuy_query=qCompressed(1.0,"&1ff$eJx9UdluwjAQ/JntIxEJCdDHHA5ELTnsII6XyIldcAtxDkeUv28CVVW1Eo+7szM7O/vkWJB0vLmuLKIbwERLz7k4dFQJWXpUUVtfGf+R9Fpxok8gwsEiCO3XzEMxCj0UujvyDLIRB1HSU2tb7rgXpsBLJdR1YDkU0E9BTEDeApEcjqJVsrk35+BiZKdBFPaArHhzWxkwx4CA2TrRdW0KvlhUoREn9oZuZbHOxhfR8Kjqt9fDOTchBuQFpe4yQ2EapDvCof3gqjjeDQSMFL3Q+jLu7Gj8vvQlzaVS8jx4xia28BTP8BxTnOMCMzLSDW0CSlYPcBNO/E09GLCgz+b4Z8LN71eNGPiR5S1aeinD0uriXTb75hbaqI87SXKB6vORWf4em+60z8+JvN1vFUN7Br9ek0TMt6ze0xzbmW7KCn2qpmMc5/03yAbFaTYwvwA6T6MS",id);
                    var VVxeSCCEfUqHsN_query;
                    VVxeSCCEfUqHsN_query=qCompressed(1.0,"&1bd$eJx9UNtSwjAQ/Zn1UYfSFuGxl4ARaXHTGcWXTkpDE7mkl6Dy96Z0xhdneNw9Z89l70IfXs+ivax85oyhVB0/Fqo6c6P0KeaGB85q/B/JLrVgjgsp0gVNgpc8JmuSxCSJNmwGulWVOvFDF3jRyApzECejzKW/CjmQv4F5QOIFYQVI1RndDsspREiCjKaJBXQt2qslLcMx0DJwbJqHCczFodlPXYlH+bxKvdzxv1Ur0traN32fq1IJbEmy6CknSUazDRPQ7YXZyiEBLdnWKu1eo0q8q1HjfgaFNkYf+9DooY8TfMQpcixwiyW7t8YuGF3fwD04iJ25QfDBPkca9KKJbR+m8WYgRcXQbAbzDrul5OHsizQflbTNdE1+THsuBRb2l+yNrLO8v/wF+vePqg==",id);
                    var mqLvnFBvleQkuK_query;
                    mqLvnFBvleQkuK_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQygX4pP/c7vnx/e+vS0qFCJJqpdMmOEbqyiC1G+XH0DUt2uZA==",id);
                    var lKmsEMsNRCxFSk_query;
                    lKmsEMsNRCxFSk_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQyMfyk+9Tu/f35469PTokIlmqh2yYwRurGKLkT5cvUNUw6uZQ==",id);
                    var PdjCpagkBxUpBQ_query;
                    PdjCpagkBxUpBQ_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQw4vxSf+p3fPz+89elpUaESTVS7ZMYI3VhFF6J8ufoGUz+uZg==",id);
                    var CuTzWjtOLyUWRj_query;
                    CuTzWjtOLyUWRj_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQy4vxSf+p3fPz+89elpUaESTVS7ZMYI3VhFF6J8ufoGU3CuZw==",id);
                    var pIfJJLygNoAwkG_query;
                    pIfJJLygNoAwkG_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQx4vxSf+p3fPz+89elpUaESTVS7ZMYI3VhFF6J8ufoGU6GuaA==",id);
                    var qfHIlyEcyDSImH_query;
                    qfHIlyEcyDSImH_query=qCompressed(1.0,"&21b$eJx9UctOwzAQ/JnlCMLNg+aYh9sGSFLs8CiXyI1NY2jj1HEL+XvcRkJCSBzt2Zmdmb2IPHg4CD1kPl0DF1oeBZ9ptYuvM4+iCXDZs91abg7MSNUmzLAQZZO/SDl0giIHCpLO0zy8rxK8xHmC83hFA1BabmTLtn3onoUZiNZIM5xYEQP886Au4GSOrZdG9kbp8XMKMcFhmRa5BVQn9HllyqMJpDxE1s2VDzOx3X9MnYbsmtuscCvkfUotis6u358SnpU40DtcxosK52VarqiA/kOYuhkdpJzWVuntId6IF3m9d97DtTJmbIN4xCc3ZEoCsiY14UTQS+RcOWBU9w/uwla8mX8GPLDlNIZ48Y1NHxXJahyK6zFZALOe9HcNi4Ij3r9uGptMdfjL6AMXpLZd0me8LKsz0yOInei0Btn2hrW1yNnOXgb8X4qPwzYYnu5fh+y4qFGFfNUtmTFCt1bRhbhYrr4BU9KuaQ==",id);
                    var XxgdkmOBKAxwFa_query;
                    XxgdkmOBKAxwFa_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjo4yhLdDHXgJWbYtJvcBLJzSRRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugGuNDyJPhcq310k3oUjYHLju03cntkRqomZoYFKB3/RYq+FRQ5kJNkkWTBQxnjJc5inEUr6oPScisbtusC9yLMQDRGmv7MChngnwd1AccLbL3UsjNKD58ziAgOiiTPLKBaoS8rEx6OIeEBsm5GE5iL3eFj5tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIrotcVYkxYoK6D6EqerBQcJpZZXeHqOteJU3B+c92ChjhjaIRyZkSmbEJxtSEU4EvUbOyAGj2n9wF3bizfwz4IEtpzbEi6Y2fZjHq2EoqoZkPsw70t3XLPRP+LDe1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQxMfyk+9Tu/f35Y9+nptkIlmqh2yYwRurGKLkT5cvUNVAOuag==",id);
                    var jsgniXsJJWMghy_query;
                    jsgniXsJJWMghy_query=qCompressed(1.0,"&21b$eJx9UdtSwjAU/Jnjow6hLdLHXgJUbYtJveBLJzSBRqEpaUD79wY644zjjI/Jnt2zu+cq9ODxKHSfTugauNDyJPhMq300Sj2KxsBlx/ZruT0yI1UTM8MClI7/IkXfCoocyEkyT7LgoYzxEmcxzqIV9UFpuZUN23WBexFmIBojTX9mhQzwz4O6gOM5tl5q2Rmlh88pRAQHRZJnFlCt0JeVCQ/HkPAAWTc3E5iJ3eFj6tRkX9+luVsi71Nqkbd2/eGc8KLEgd7jIlqUOCuSYkUFdB/CVPXgIOG0skqbx2grXuXo4LwHa2XM0AbxyITckinxyZpUhBNBr5Fz44BR7T+4CzuxMf8MeGDLqQ3xolubPszj1TAUVUMyH2Yd6e5rFvonfHjb1jaZavGX0UcuSGW7pC94WZQXpkcQO9NpBbLpDGsqkbG9vQz4vxSf+p3fPz+89elpUaESTVS7ZMYI3VhFF6J8ufoGVGWubA==",id);
                    var ImkQdYMHBtQVKa_query;
                    ImkQdYMHBtQVKa_query=qCompressed(1.0,"&21c$eJx9UF1zmzAQ/DPXx2YsA4555ENOaAI4EmnrvDAyuhg1NsJCdsK/j2xmOtPpTB7v9nZvd7/FATyd0Iz5gm9BolFnlCujD8ksDziZg1SDOGzV7iSs0l0qrIhIPv8fqcYeOfGgZNldVkSPdUrXtEhpkWx4CNqonerEfoj8q7AA7Kyy44UVC6B/B+4DTe+o89KqwWozLZeQMBpVWVk4QPdori8zGc8hkxFxbm4WsML98W3ptezQ/shLvybBuzJY9u798ZLwqiSBP9Aqua9pUWXVhiMMb2ibdnKQSd44pdenZIe/1ezo/Ym22tqpDRawBbtlSxayLWuYZMi/E+/GA6v7L3Af9vhqvzgIwJXTWhYkty59XKab6ShppmQhrAY2PLQiDs/0+LJrXTLd0w9rThJZ47rkv+i6qq/MgBFxofMGVDdY0TVYiAPyOZDZP5LP4z4cfz6+jPn5viE1Weh+LaxF0zlJH5JyvfkE+12ulQ==",id);
                    var AtQuhBneEpkzmW_query;
                    AtQuhBneEpkzmW_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DAj5T/Jp3IXj88PbmJ/uGlKTue5Xwlo0nZP0ISlX60/7jq6W",id);
                    var CWqrjiZqyqVPZs_query;
                    CWqrjiZqyqVPZs_query=qCompressed(1.0,"&21c$eJx9UMtu2zAQ/JntsUGoh2Md9aATNZHkkGpa5yLQ4sZiY4syRbvV35e2gAJFgBx3Z2d2Zr4kITyf0EzFgm9BolFnlCujD+ltEXLigVSjOGzV7iSs0n0mrIhJ4X1E6mlATnyoWH6fl/FTk9E1LTNaphsegTZqp3qxH+PgKiwAe6vsdGElAui/gQdAs3vqvHRqtNrMyyWkjMZ1XpUO0AOa68tcJh7kMibOzc0CVrg/vi/9jh26b0UVNCT8rQxWg3t/vCS8Kkngj7ROHxpa1nm94QjjO9q2mx3kkrdO6e053eFPdXv0f8Vbbe3cBgvZgt2xJYvYlrVMMuRfiX/jg9XDJ3gAe3yznxyE4MrpLAvTO5c+qbLNfJS2c7IIViMbHzuRRGd6fN11Lpke6B9rThJZ67rkP+i6bq7MkBFxofMWVD9a0bdYigNyD4j3n+T3aR9NL0+vU3F+aElDFnpYC2vR9E4ygLRab/4C+7+ulw==",id);
                    var TyWFXKmkGfWvaz_query;
                    TyWFXKmkGfWvaz_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DIj3n+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/78K6Y",id);
                    var YFjZvFswHZcosb_query;
                    YFjZvFswHZcosb_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DIj/n+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/8Ia6Z",id);
                    var lUunLtAehroSXF_query;
                    lUunLtAehroSXF_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DEjwn+TTuAvH54e3MT/dNaQmc92vhLVoOifpQ1Ku1p/8Uq6a",id);
                    var FYFkRCFNkmgRjT_query;
                    FYFkRCFNkmgRjT_query=qCompressed(1.0,"&21c$eJx9UMtu2zAQ/JntsUFoPWId9aATNZHkkGpa5yLQ4sZiY4syRbvV35e2gAJFgBx3Z2d2Zr4kATyf0ExFyLcg0agzypXRh/S2CDhZgFSjOGzV7iSs0n0mrIhJsfiI1NOAnHhQsfw+L+OnJqNrWma0TDc8Am3UTvViP8b+VVgA9lbZ6cJKBNB/A/eBZvfUeenUaLWZl0tIGY3rvCodoAc015e5TBaQy5g4NzchrHB/fF96HTt034rKb0jwWxmsBvf+eEl4VZLAH2mdPjS0rPN6wxHGd7RtNzvIJW+d0ttzusOf6vbo/Yq32tq5DRawkN2xJYvYlrVMMuRfiXfjgdXDJ7gPe3yznxwE4MrpLAvSO5c+qbLNfJS2c7IIViMbHzuRRGd6fN11Lpke6B9rThJZ67rkP+i6bq7MgBFxofMWVD9a0bdYigPyBZDwP8nv0z6aXp5ep+L80JKGhHpYC2vR9E7Sh7Rab/4C/IOumw==",id);
                    var hjmyXdrZEGNwkQ_query;
                    hjmyXdrZEGNwkQ_query=qCompressed(1.0,"&21c$eJx9UF1zmzAQ/DPXx2YiA7Z55ENOaAI4EmnrvDAyuhg1NsJCdsK/j2xmOtPpTB7v9nZvd7/FATyd0Iz5nG9BolFnlCujD8ltHnAyA6kGcdiq3UlYpbtUWBGRfPY/Uo09cuJBybK7rIge65SuaZHSItnwELRRO9WJ/RD5V2EB2FllxwsrFkD/DtwHmt5R56VVg9VmWi4hYTSqsrJwgO7RXF9mMp5BJiPi3NzMYYX749vSa9mh/ZGXfk2Cd2Ww7N374yXhVUkCf6BVcl/TosqqDUcY3tA27eQgk7xxSq9PyQ5/q9uj9yfaamunNljA5mzBlixkW9YwyZB/J96NB1b3X+A+7PHVfnEQgCuntSxIFi59XKab6ShppmQhrAY2PLQiDs/0+LJrXTLd0w9rThJZ47rkv+i6qq/MgBFxofMGVDdY0TVYiAPyGZDFP5LP4z4cfz6+jPn5viE1met+LaxF0zlJH5JyvfkE/LSunA==",id);
                    var TzWbTCRvgKUYOj_query;
                    TzWbTCRvgKUYOj_query=qCompressed(1.0,"&21c$eJx9UF1vozAQ/DN7j1fVAdLwyIfTci2Q2vQjfUEO3gZfE0yMkzv+fZ0gnXSq1Mfd2ZmdmR9xAI9HNGM+5xuQaNQJ5dLofXKdB5zMQKpB7DdqexRW6S4VVkQkn31FqrFHTjwoWXabFdFDndIVLVJaJGsegjZqqzqxGyL/IiwAO6vseGbFAui/gftA01vqvLRqsNpMywUkjEZVVhYO0D2ay8tMxjPIZEScm6s5LHF3+Fh4Ldu3v/LSr0nwRxkse/f+cE54UZLA72mV3NW0qLJqzRGGD7RNOznIJG+c0vtjssVXdX3wfkcbbe3UBgvYnN2wBQvZhjVMMuQ/iXflgdX9N7gPO3y33xwE4MppLQuSG5c+LtP1dJQ0U7IQlgMb7lsRhyd6eNu2Lpnu6V9rjhJZ47rkL3RV1RdmwIg403kDqhus6BosxB75DMj/kk/jLhyfH97G/HTXkJrMdb8S1qLpnKQPSblafwL85a6d",id);
                    var VPVPzHeamYIKEE_query;
                    VPVPzHeamYIKEE_query=qCompressed(1.0,"&256$eJx9kctu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhQN65Z+YOv8Q+vJyFnvKA7oALLS+Cr7Q6Jos8IAt7+hQ5wOXIjjt5ODMjVZ8ywyKUO/8r1TQIilwoSbbOiui5TvEGFykuki0NQWl5kD3rxsibwQxEb6SZrq6YAf57oR7gdI3tRK0cjdK3xyUkBEdVVhZWUIPQc8uMxw5kPEJ2mvsAVqI7vS/dlhzbr3np1cj/JbUoB9v+dM05kzjQJ1wljzUuqqzaUgHjuzBNe5sg47SxpP1LchA/5OLk/ox2yph5Jz7xSUAeyJKEZEcawomgd8i9d8Go4RPdg07szScFPtjltIb4yYNNH5fp9laUNLdkIaxGMj61LA4v+PR2aG0yNeDfRp+5II3dJX3Fm6qenT5B7GqnDch+NKxvRMGO9mfgX+K3qQun789vU355bFCNAjVsmDFC95boQVJuPlgE7a0fffjvHA9WTpquTbeOX1GuL9ISbCTH/QNp4b5p",id);
                    var IzJciDaDXsxvDB_query;
                    IzJciDaDXsxvDB_query=qCompressed(1.0,"&256$eJx9kctu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhQN65Z+YOv8Q+vJyFnvKA7oALLS+Cr7Q6Jos8IAt7+hQ5wOXIjjt5ODMjVZ8ywyKUO/8r1TQIilwoSbbOiui5TvEGFykuki0NQWl5kD3rxsibwQxEb6SZrq6YAf57oR7gdI3tRK0cjdK3xyUkBEdVVhZWUIPQc8uMxw5kPEJ2mvsAVqI7vS/dlhzbr3np1cj/JbUoB9v+dM05kzjQJ1wljzUuqqzaUgHjuzBNe5sg47SxpP1LchA/5OLk/ox2yph5Jz7xSUAeyJKEZEcawomgd8i9d8Go4RPdg07szScFPtjltIb4yYNNH5fp9laUNLdkIaxGMj61LA4v+PR2aG0yNeDfRp+5II3dJX3Fm6qenT5B7GqnDch+NKxvRMGO9mcg/If4berC6fvz25RfHhtUo0ANG2aM0L0lepCUmw8WQXvrRx/+O8eDlZOma9Ot41eU64u0BBvJcf8Aake+ag==",id);
                    var MNFpscFmlQNeTi_query;
                    MNFpscFmlQNeTi_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAfQ4h/kt6kLp+/Pb1N+eWxQjQI1bJgxQvcW6UFSbj5gBO0pAvThv3M8WDlpujbdOn5Fub5IS7CZHPcPG0O+kw==",id);
                    var ySLovXuwOcIFCB_query;
                    ySLovXuwOcIFCB_query=qCompressed(1.0,"&257$eJx9kFtzmzAQhf/M9jEZi1vMIxfZoQngSLSp88LISDZqMMJCdsu/r4xnepnO5EUzq7Pn2z37Kfbh5Sz0lAd0B1xoeRF8pdUxWeQBWdjXp8gBLkd23MnDmRmp+pQZFqHc+V+ppkFQ5EJJsnVWRM91ije4SHGRbGkISsuD7Fk3Rt4MZiB6I810dcUM8O+CeoDTNbYbtXI0St8+l5AQHFVZWVhBDULPIzMeO5DxCNlt7gNYie70vnRbcmw/56VXI/+H1KIc7PjTNedM4kCfcJU81riosmpLBYzvwjTtbYOM08aS9i/JQXyTi5P7PdopY+ab+MQnAXkgSxKSHWkIJ4LeIffeBaOGD3QPOrE3HzT4YI/TGuInDzZ9XKbbW1PS3JKFsBrJ+NSyOLzg09uhtcnUgH8afeaCNPaW9BVvqnp2+gSxq502IPvRsL4RBTsK6gBC/yC/TF04fX1+m/LLY4NqFKhhw4wRurdID5Jy8wdG0J4i+Mt/53iwctJ0bbp1/IpyfZGWYDM57i8bqb6U",id);
                    var rdLYzoZQkKYVzb_query;
                    rdLYzoZQkKYVzb_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAeQ8w/y29SF0/fntym/PDaoRoEaNswYoXuL9CApNx8wgvYUAfrw3zkerJw0XZtuHb+iXF+kJdhMjvsHHA++lQ==",id);
                    var ToiBckljUPCHGD_query;
                    ToiBckljUPCHGD_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAeQ+w/y29SF0/fntym/PDaoRoEaNswYoXuL9CApNx8wgvYUAfrw3zkerJw0XZtuHb+iXF+kJdhMjvsHHHW+lg==",id);
                    var jYtgbHUXlGDReb_query;
                    jYtgbHUXlGDReb_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAeQ9w/y29SF0/fntym/PDaoRoEaNswYoXuL9CApNx8wgvYUAfrw3zkerJw0XZtuHb+iXF+kJdhMjvsHHNu+lw==",id);
                    var OwBuHtdINIAeWn_query;
                    OwBuHtdINIAeWn_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAeQ/w/y29SF0/fntym/PDaoRoEaNswYoXuL9CApNx8wgvYUAfrw3zkerJw0XZtuHb+iXF+kJdhMjvsHHUG+mA==",id);
                    var dCYeXeNTgthZfQ_query;
                    dCYeXeNTgthZfQ_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAdQ8A/y29SF0/fntym/PDaoRoEaNswYoXuL9CApNx8wgvYUAfrw3zkerJw0XZtuHb+iXF+kJdhMjvsHHae+mQ==",id);
                    var DkPzEWNpPxwTpA_query;
                    DkPzEWNpPxwTpA_query=qCompressed(1.0,"&257$eJx9kFtvozAQhf/M7GOrmFvCIxcnZVsgtdntpi/IASd4SzAxTlr+/TpE2qiq1BdL4zPnmznzI3Th+cTVmHp0CzVX4szrpZKHaJZ6ZGZelyILajGww1bsT0wL2cVMswCl1lelGHtOkQ05SVZJFjyVMV7jLMZZtKE+SCX2omPtEDgTmAHvtNDjxRUywP8L6gCOV9hs1IhBS3X9XEBEcFAkeWYE2XM1jUzq0IKkDpDZ5t6DJW+Pbwu7IYfmZ5o7JXLfheJ5b8YfLzknUg30ERfRQ4mzIik2lMPwxnXVXDdIaloZ0u452vM/Yna0/wZbqfV0E5e4xCNzsiA+2ZKK1ITTO2Tf26Bl/43uQMt3+psGF8xxGk3caG7Sh3m8uTZF1TWZD8uBDI8NC/0zPr7uG5NM9vhDq1PNSWVuSV/wuignp0sQu9hpBaIbNOsqnrEDpxag+Sfkr7H1x99Pr2N6fqhQiTzZr5nWXHUG6UCUr28wgnYUAbr57ywHllYcr3S7Cl9Qqs7CEEwmy/4HHg2+mg==",id);
                    var DknwjTYrqKoEdI_query;
                    DknwjTYrqKoEdI_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAfQv8hvUxdO35/fpvzy2KAaBWrYMGOE7i3Sg6TcfMAI2lME6MN/53iwctJ0bbp1/IpyfZGWYDM57h8ec76b",id);
                    var HpewaHvHqQrSYD_query;
                    HpewaHvHqQrSYD_query=qCompressed(1.0,"&257$eJx9kMtu2zAQRX9mukxg6hVrqQftqIkkh1SbOhuBFmmLjSzKFO1Wf19aBhoUBbIhMLxzz8ydL7EPL2ehpzygO+BCy4vgK62OySIPyMK+PkUOcDmy404ezsxI1afMsAjlzv9KNQ2CIhdKkq2zInquU7zBRYqLZEtDUFoeZM+6MfJmMAPRG2mmqytmgP8W1AOcrrHdqJWjUfr2uYSE4KjKysIKahB6Hpnx2IGMR8hucx/ASnSn96XbkmP7NS+9Gvm/pBblYMefrjlnEgf6hKvkscZFlVVbKmB8F6ZpbxtknDaWtH9JDuKHXJzcn9FOGTPfxCc+CcgDWZKQ7EhDOBH0Drn3Lhg1fKJ70Im9+aTBB3uc1hA/ebDp4zLd3pqS5pYshNVIxqeWxeEFn94OrU2mBvzb6DMXpLG3pK94U9Wz0yeIXe20AdmPhvWNKNhRUAdQ+A/y29SF0/fntym/PDaoRoEaNswYoXuL9CApNx8wgvYUAfrw3zkerJw0XZtuHb+iXF+kJdhMjvsHHtm+nA==",id);
                    annotation { "Feature Name" : "Boolean 5" }
                    booleanBodies(context, id + "Fd5cy9OajYF5baB_16", { "operationType" : BooleanOperationType.UNION, "tools" : qUnion([HZryXDwiFpOxFn_query, dRFOtJCEWKPJxZ_query, disQbKdudGqfuy_query, VVxeSCCEfUqHsN_query, mqLvnFBvleQkuK_query, lKmsEMsNRCxFSk_query, PdjCpagkBxUpBQ_query, CuTzWjtOLyUWRj_query, pIfJJLygNoAwkG_query, qfHIlyEcyDSImH_query, XxgdkmOBKAxwFa_query, jsgniXsJJWMghy_query, ImkQdYMHBtQVKa_query, AtQuhBneEpkzmW_query, CWqrjiZqyqVPZs_query, TyWFXKmkGfWvaz_query, YFjZvFswHZcosb_query, lUunLtAehroSXF_query, FYFkRCFNkmgRjT_query, hjmyXdrZEGNwkQ_query, TzWbTCRvgKUYOj_query, VPVPzHeamYIKEE_query, IzJciDaDXsxvDB_query, MNFpscFmlQNeTi_query, ySLovXuwOcIFCB_query, rdLYzoZQkKYVzb_query, ToiBckljUPCHGD_query, jYtgbHUXlGDReb_query, OwBuHtdINIAeWn_query, dCYeXeNTgthZfQ_query, DkPzEWNpPxwTpA_query, DknwjTYrqKoEdI_query, HpewaHvHqQrSYD_query]), "targets" : qUnion([]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fd5cy9OajYF5baB_16(id));
        features.FhvAw7W44wgyBrk_16 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFhvAw7W44wgyBrk_16 = { "Mzmj6KPI94b9" : [0.0037123867069486466, -0.020000000000000007, 0.0, 0.040000000000000036, 0.007424773413897288], "WDzobpyiZPh9" : [0.0, -0.010714568037721672, 2.2204460492503128E-16, -0.9999999999999999, -0.010714568037721669, 0.009285431962278334] };
                    {
                    }
                    var iEnsgeoRphkUrg_query;
                    iEnsgeoRphkUrg_query=qCompressed(1.0,"&724$eJydlVF3ojoUhf9M5mXW0mUCiDwCAkUFNNCp9MUVIChViUKs1V8/gU4dO1en996HrKAc9tn7SyDfDAXMDrQ6eUqYgIxWxSvN7IptdWT2vH4IEciKmmyTYnkgvGDlkHCiQw/980502tEQSiDAruP6+mQxtKaWP7R8Mw41wKpiWZRkU+t9IayEBNCSF/zUPGUQYF1+hDKwho4l3KyKmrPq/c8BMLGlR27gixtsR6u2pZsZCLiZDkMIu31g12HAnTwm6dYp13ChHIuKBjvRfd9EbIUyEI6tyHxYWH7kRnFIQb2mPF29G3CzMBVCNZ5y38HxbBoFCeOcbRvPWMF9rOIB1nCCU5xhGnag1JUAZ7u/3JfBhub8TkEqwiaBtT6fkLmR7hV1YTcDcnBSl71ZZYbma49XxTbI83pXFeXyrjaR5s8MkdkRWxpWTFWwtXXTaupCFRR1yEnFbayZ6TtCDdjMITHTyeOTzdL1eqGwnfXGq0NGcdosgj5dNAqio4p7bd9eu1M+ZjWEvettZJOU1h8Vn31+NFVFOqUrLjoU2Ov9dMBo+eZmP+ynl0X/l9T3La2W1A60yehQJJA+nZ6fT4veJahSZ8bklBbK2Hv9o0MHqd0OGoihiUHESLoi+7Yhx0UoFbjeFLt+dMsjRv1LD8l50H1ZivazpLquIKICJRg2bwVGWMKyLuYBRlRUQdqWwTy6Y6fJjSRgH/tSGczTp/kxnllOGw21QDGS/8LvlpzAmFabwdIsnwcps+TjAv4Gpa1W+3nmU7OefAVKksVMQRvvJhxpcNG1eweHx5WRmPvddUV6C45EsJT/Fzj4EcFNMd2MfSNfZW0chH4L3POvib2lgYSxDSUl2xnvF2LNFeBZ2LH+N97zcjrSx0gjOTzq+Apv3/O8NTMez3s8/BJv/gVemV7e/w5MAT++nedr9SVC8ctVlYJuIVZ6WFGuEdtfIB6vZ6a7Kvsvk2C0df4tYlkRORIx0iaH/OGip0ORRf71yTGCYXwlkndzYDtUPgf5KCx+MGNUbAmnJitLmooPfrBrV2j46HkxRs2JYs0jC38+US7OBPSirDkpU+qTrTiAAPxkVhM7gO2mhHNaNUsvAzOYxn8GayiIDPZx5WlSH749uH5CVgu1DfUTMVwXBA==",id);
                    annotation { "Feature Name" : "Sketch 19" }
                    var sketch = newSketch(context, id + "FhvAw7W44wgyBrk_16", { "sketchPlane" : qUnion([iEnsgeoRphkUrg_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skText(sketch, "Mzmj6KPI94b9", { "index" : "0", "fontName" : "Poppins-Bold.ttf", "text" : "Battery", "mirrorHorizontal" : false, "mirrorVertical" : false });
                    skLineSegment(sketch, "WDzobpyiZPh9", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "44kplza5522q", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "Mzmj6KPI94b9.sketch_text.ascent" });
                    }
                    {
                        skConstraint(sketch, "b1z4yNAcbHNi", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "Mzmj6KPI94b9.sketch_text.baseline", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(40 * millimeter), 'expression' : "40 mm" }.value, "labelRatio" : 0.4020503476862031, "labelDistance" : 0.060711113087364724 * meter });
                    }
                    {
                        var ZAxqMTGnJXNVeL_query;
                        ZAxqMTGnJXNVeL_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "WDzobpyiZPh9.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "WDzobpyiZPh9.start", "externalSecond" : qUnion([ZAxqMTGnJXNVeL_query]) });
                    }
                    {
                        skConstraint(sketch, "WDzobpyiZPh9.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "WDzobpyiZPh9.end", "localEntity2" : "Mzmj6KPI94b9.sketch_text.left" });
                    }
                    {
                        skConstraint(sketch, "44oYHhykdTzS", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "WDzobpyiZPh9" });
                    }
                    {
                        skConstraint(sketch, "hK6MePmoAcVQ", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "WDzobpyiZPh9", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5615463847333609, "labelDistance" : -0.04768419957411956 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFhvAw7W44wgyBrk_16);
                    skSolve(sketch);
                }
            };
        try(features.FhvAw7W44wgyBrk_16(id));
        features.FUWYYh3SGEv9q97_16 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var sZQpHFOggNWBLP_query;
                    sZQpHFOggNWBLP_query = qSketchRegion(id + "FhvAw7W44wgyBrk_16", true);
                    var GoMRaQdxwAkrcO_query;
                    GoMRaQdxwAkrcO_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMgLy6MXmZjgBckNkBePbAmipl6QRYjz6ytIJiHT6Yu2Kx2d79wfngPWJy6HeEpKwLgUL5yFsq39cTzBY9fUs4PHl5FQwBsl1JAPHfcoQJ8bYgMULJAWeBK9auX74Qz4GLl5lCa60HZcUiXaJmKeCSLmQgKhMTWg4Rh6MQHh8zGbtbx5jdhDuPldTD68/Ky5PPAwna+WJ1FCvhkeH4difBaSpx2Zg+PF/PU/Bsg9yv27AiV5lO8IB/0zV9XTu8+IkQo4PfNWQyWc+/gFQ2xiC9vY8WfazWhujKgxKo1RZYyYMQWi7qRoFJ6RKYjiDEdJ/pXF12M8xTM8x1SrW4s7N7Gt/Lgu5c0Fri/sCTQBEz2tS3E4XYMIqKIujM1/K1caaIEUR4socVdFgDKUBCjxdxq4leIgGvqnd01cYWhi6Fu6AV4a7P6Do/Odg/A8sZp0W222590aLYpx26FXJU9M29OdJRuU5cVVBDoXW7r3UJPaGgRWN8J7Yw/CBbff0v2SiIfWW4qaKu63TcMr3fu003oOCH7FsZaaXDjQNkf4O8enqo5NNL2iTcUTWmtsAG8ISm287TKqFJeN1rWBn2a7v95a2AQ=",id);
                    annotation { "Feature Name" : "Extrude 20" }
                    extrude(context, id + "FUWYYh3SGEv9q97_16", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([sZQpHFOggNWBLP_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([GoMRaQdxwAkrcO_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FUWYYh3SGEv9q97_16(id));
        features.F2tLcJvtdk3582x_23 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF2tLcJvtdk3582x_23 = { "tWyGPk18ycSM.bottom" : [0.0011111212079413235, 0.01936032225579054, 1.0, 0.0, -8.323699491296395E-4, 1.4728765409291944E-4], "tWyGPk18ycSM.top" : [0.001833635682779137, -0.016759084537625313, 1.0, 0.0, -0.0015548844239674509, -5.752268207448923E-4], "tWyGPk18ycSM.left" : [2.7875125881168507E-4, 0.001300618859082614, 6.123233995736766E-17, -1.0, -0.018059703396707927, 0.018059703396707927], "tWyGPk18ycSM.right" : [0.0012584088620342438, 0.001300618859082614, 6.123233995736766E-17, -1.0, -0.018059703396707927, 0.018059703396707927] };
                    {
                    }
                    var pawiJYweaKvBhq_query;
                    pawiJYweaKvBhq_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 21" }
                    var sketch = newSketch(context, id + "F2tLcJvtdk3582x_23", { "sketchPlane" : qUnion([pawiJYweaKvBhq_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "tWyGPk18ycSM.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "tWyGPk18ycSM.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "tWyGPk18ycSM.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "tWyGPk18ycSM.right", { "construction" : false, "index" : "0" });
                    {
                        var JxbBaBgWEyLvSy_query;
                        JxbBaBgWEyLvSy_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S12.6$FhvAw7W44wgyBrk_16wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.b.8$Mzmj6KPI94b9sketch_textstroke-5R4R5R6R7S7$isStartFR8CbA1S12.9$FUWYYh3SGEv9q97_16opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "tWyGPk18ycSM.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.bottom.start", "externalSecond" : qUnion([JxbBaBgWEyLvSy_query]) });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.top", "localSecond" : "tWyGPk18ycSM.left" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.bottom", "localSecond" : "tWyGPk18ycSM.top" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.left", "localSecond" : "tWyGPk18ycSM.right" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.top" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.bottom.start", "localSecond" : "tWyGPk18ycSM.left.start" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.bottom.end", "localSecond" : "tWyGPk18ycSM.right.start" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.top.start", "localSecond" : "tWyGPk18ycSM.left.end" });
                    }
                    {
                        skConstraint(sketch, "tWyGPk18ycSM.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "tWyGPk18ycSM.top.end", "localSecond" : "tWyGPk18ycSM.right.end" });
                    }
                    {
                        var ZsFfundXZZJKSl_query;
                        ZsFfundXZZJKSl_query=qCompressed(1.0,"&248$eJyNkV1vgjAYhf9Md6kRhQKXBYprHOhaFsMVKdJI5xQs9YP9+oHExWQX7rJ9n55z3tMXzwLvJ6HaCDJjCgrZ8H0utyeuZXUIuObIiKZ/J0lbC2bMwJKSOYnRWxbgFY4DHPspc0Gl5FYe+FeDoD+JLMaBOGip2/6VxwH+PTAT4GCOWQ5K2ehKDZcO8ClGCVnG3aCqhbpZksKbAlIgo0szhiAsz+hir03zsm09tcsMeJFKLOvO/tjvc1MqAFvgxH/NcJyQJGUCNDuhN+WQgBRsM87HLoi+959wsSKumbsDkGlx1Y1W1U6MHLNfgprUopDa1KGc5nRDCzbqgoyMWSdwJ61/k/AJye+kMXlm/4A+839AITV92PUfIh/3NLOBbJjmSofU8fOhZheEH+s0LWdsjs/u0bW7mqsaX7U6FYLm/U+hVdZL/ACGILbZ",id);
                        var iHHRdXSZKVxblr_query;
                        iHHRdXSZKVxblr_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S12.6$FhvAw7W44wgyBrk_16wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.b.a$Mzmj6KPI94b9sketch_textstroke-106R4R5R6R7S7$isStartFR8CbA1S12.9$FUWYYh3SGEv9q97_16opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "KigBd2SjEqud", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(ZsFfundXZZJKSl_query, iHHRdXSZKVxblr_query)]), "localSecond" : "tWyGPk18ycSM.left" });
                    }
                    {
                        var ePISkUWIsaiKSt_query;
                        ePISkUWIsaiKSt_query=qCompressed(1.0,"&248$eJyNkV1vgjAYhf9Md6kRhQKXBYprHOhaFsMVKdJI5xQs9YP9+oHExWQX7rJ9n55z3tMXzwLvJ6HaCDJjCgrZ8H0utyeuZXUIuObIiKZ/J0lbC2bMwJKSOYnRWxbgFY4DHPspc0Gl5FYe+FeDoD+JLMaBOGip2/6VxwH+PTAT4GCOWQ5K2ehKDZcO8ClGCVnG3aCqhbpZksKbAlIgo0szhiAsz+hir03zsm09tcsMeJFKLOvO/tjvc1MqAFvgxH/NcJyQJGUCNDuhN+WQgBRsM87HLoi+959wsSKumbsDkGlx1Y1W1U6MHLNfgprUopDa1KGc5nRDCzbqgoyMWSdwJ61/k/AJye+kMXlm/4A+839AITV92PUfIh/3NLOBbJjmSofU8fOhZheEH+s0LWdsjs/u0bW7mqsaX7U6FYLm/U+hVdZL/ACGILbZ",id);
                        var PIvhHEuVQocfBj_query;
                        PIvhHEuVQocfBj_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S12.6$FhvAw7W44wgyBrk_16wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.b.9$Mzmj6KPI94b9sketch_textstroke-85R4R5R6R7S7$isStartFR8CbA1S12.9$FUWYYh3SGEv9q97_16opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "PVc4eeG5NAsr", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(ePISkUWIsaiKSt_query, PIvhHEuVQocfBj_query)]), "localSecond" : "tWyGPk18ycSM.right" });
                    }
                    skSetInitialGuess(sketch, initialGuessF2tLcJvtdk3582x_23);
                    skSolve(sketch);
                }
            };
        try(features.F2tLcJvtdk3582x_23(id));
        features.FC4bc1QKIpUZfLl_23 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var EIgVnETZcbaCmG_query;
                    EIgVnETZcbaCmG_query = qSketchRegion(id + "F2tLcJvtdk3582x_23", true);
                    var TZepHhlXtyQJuj_query;
                    TZepHhlXtyQJuj_query=qCompressed(1.0,"&239$eJyNkVtzgjAQhf/M9lFGLqI8cok2YwWb0HF4YoJkJLUKhnihv75BOr70oT4m+53ds2dfggm8n7nsVhNqWlCKlh0KsTszJepjxBTzzZX1t5J2DaemDQnBCxz7b3mE1iiOUBxm1INaip04sq/Wd8OxbsyAH5VQXa8KGKDHgzqAogWiBVSiVbUcPmcQEuSnOIl1oW64vI/EZWABLn1TuzFcmFcX/zrdOM511wVyn5vuVUieNHr8qd/n3qkEukRp+JqjOMVpRjm0e6621eAAl3RrFMYMVt+HT3e5xp5TeAOQK35TrZL1no/G/Q7EIRPikimZEUYKsiUlHWkfI9PW+l/QfBa0/gG9B/g8aT9NOsQJXZ18kETZAIfFkKoH849NllU2XaCLd/KmOtW6QTclzyUnhb4j3aB1mvfKH+iysl4=",id);
                    var UxQbJtYvrozcgT_query;
                    UxQbJtYvrozcgT_query=qCompressed(1.0,"&23c$eJyNUU1zgjAQ/TPbo07RAHLkI9qMFWxCx+HEBMlIahUMUUt/fYNMe+mF4+6+fe/t26fAhrerUN3GZtYMStnyUyEPV65lfY645r61mf2fpF0jmDWHhJIVif3XPMJbHEc4DjPmQa3kQZ75Z+s74bMh5iDOWuqu3wo44L+CIcDRCrMCKtnqWg3NBYQU+ylJYjOoG6EekqQMZkBK3zJupg4sq5t/d3cI3Q9doI655dylEklj5C/9PQ+mEtgap+FLjuOUpBkT0B6F3leDA1Ky/bSYerD5Pn046y3xUOENgFyLL91qVR/FZGb3R1BEbepQly4opwXd05JNjJGJNTcEv0hnNNIdi0Sj1dFodeRSFDom/CCJsgEcFkOwHizfd1lWzdkK37yL55pg6wZ/aXUtBS3MK9kOb9O83/wB2DyzFQ==",id);
                    var pXjlnpiSMbaQaf_query;
                    pXjlnpiSMbaQaf_query=qCompressed(1.0,"&23c$eJyNkVtzgjAQhf/M9lFH5KJ55BJtxgo2oePwxATJSGoVDPFCf32DTPvSFx+T/fbs2bMvgQvvF6G6tcusKZSy5cdC7i9cy/oUcc19az39X0m7RjDLhoSSJYn9tzzCGxxHOA4zhqBWci9P/Kv1vXBihDmIk5a667sCDvjvwRzA0RKzAirZ6loNn3MIKfZTksSmUDdCPUaSMpgCKX3LuBl7sKiu/m22dZzbvgvUIbe8m1Qiacz4c7/PQ6kEtsJp+JrjOCVpxgS0B6F31eCAlGw3LsYI1t/HT2+1Icgp0ADkWtx1q1V9ECNn3i9BHepSj87onHJa0B0t2cgYGVm2Efgl0bOkO3mW9OynSedp0lChZ8IPkigb4LAYgkWw+NhmWWWzJb6iM5qZYOsG37W6lIIW5pRsizdp3nf+AN9Xsxs=",id);
                    var osDCeUeQUVsrMs_query;
                    osDCeUeQUVsrMs_query=qCompressed(1.0,"&23c$eJyNkUlvwjAQhf/M9AhqFrIcsxhqURJqp0I5RQ6xiEshwTFL+utriOillxzt+ebNmzcv4Qw+zlz2qxk1TKhExw6l2J2ZEs0xZooFxsr8X8n6llPDgpTgBU6C9yJGa5TEKIly6kMjxU4c2XcXONGrFmbAj0qo/t4VMkB/D2oDiheIllCLTjVy+PQgIijIcJroQtNy+RiJq9AEXAWGdjN1YF5fgqu7se3rrg/lvjCcq5A8bfX4032fh1IFdImy6K1ASYaznHLo9lxt68EBruh2Wk59WP0cvpzlGvt26Q9AofhNdUo2ez5xHksQm8yIQ1ziEUZKsiUVnWgjE8PSAk/SHU16Y0nPGE2ao0mL2JGjww/TOB/gqByC9WH+ucnz2qILdPFPvquDbVp0U/JccVLqU9INWmfFvfMX5kazJA==",id);
                    var SJorGSPBuOJIym_query;
                    SJorGSPBuOJIym_query=qCompressed(1.0,"&23f$eJyNkctuwjAQRX9mugQRSAxZ5mGoRUmonQplFTnEIi6FBMe8+vV1iKiQuqBLe87ce2fmxXfg/SjUdeEwawiFbPgul5sj17Lah1xzz1oM/1aSay2YNYKYkhmJvLcsxEschTgKUuZCpeRG7vlX46FgYIQ5iL2W+tp2+Rzw74PZgMMZZjmUstGV6j4nEFDsJSSOTKGqhbpZksIfAik8y6TpI5iWJ+88Xtn2eXP11Taz0FkqEdfG/tDOc1MqgM1xErxmOEpIkjIBzVboddklIAVb9/O+C4vv3SeaL4lr524HZFpcdKNVtRW9id0OQW3qUETHdEI5zemaFqxngvSskRG4k86/SfSE5HfSGjyzf0Cf+T+giNoBMvv34zDt6CDvduvC9GOVpuWIzfDJPbhjs9uqxhetjoWgubkmW+FlkrWdPxK1tCA=",id);
                    var xKYIkFAkavrYIz_query;
                    xKYIkFAkavrYIz_query=qCompressed(1.0,"&242$eJyNkctywjAMRX9GXcJgyIMs8zDUQ0monQ6TVcYhHuJSSHDMI/36OmSGTTcsJR1dXUlvgQ2fF6G6tc3QFErZ8mMh9xeuZX2KuOY+Wk//V9KuEQzNIKFkSWL/I4/wBscRjsOMeVAruZcn/tP6TjgxwhzESUvd9V0BB/wMmAU4WmJWQCVbXashOYeQYj8lSWwKdSPUYyQpgymQ0kfGzdiBRXX1b+7Wsm77LlCHHDk3qUTSmPHnfp+HUglshdPwPcdxStKMCWgPQu+qwQEp2W5cjDmsf4/fzmpDPKvwBiDX4q5breqDGKGJ229BLWpTh7p0Tjkt6I6WbGScjNDMKDzR+euo9zKK7NdR53XUpVbomBcESZQNdFgM5/Vg8bXNsmrGlvjqnT3XnLdu8F2rSyloYR7KtniT5n3nH1oXtSI=",id);
                    var XDJCuZdAHgPhMH_query;
                    XDJCuZdAHgPhMH_query=qCompressed(1.0,"&242$eJyNkU1zgjAQhv/M9qhjAFGOfESbsYJN6DicmCAZSa2CIX711zfIjJdeOO7us+++u/sWTOHzItRjPWXIglK2/FjI/YVrWZ8irrmP1tb/SvpoBEM2JJQsSex/5BHe4DjCcZgxD2ol9/LEf1rfDSdGmIM4aakfXVfAAb8C5gCOlpgVUMlW16pPziGk2E9JEptC3Qj1HEnKwAJS+si4GbuwqK7+bbZ1nNv+EahDjtybVCJpzPhzt89TqQS2wmn4nuM4JWnGBLQHoXdV74CUbDcuxhzWv8dvd7UhnlN4PZBrcdetVvVBjBCad1tQh06pS2d0Tjkt6I6WbGScjJBtFF6oNxi1JsNRezjqDEcNFrrmBUESZT0dFv15PVh8bbOsstkSX72zNzPnrRt81+pSClqYh7It3qR51/kHV3i1HA==",id);
                    annotation { "Feature Name" : "Extrude 22" }
                    extrude(context, id + "FC4bc1QKIpUZfLl_23", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([EIgVnETZcbaCmG_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(0.25 * millimeter), 'expression' : "0.25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([TZepHhlXtyQJuj_query, UxQbJtYvrozcgT_query, pXjlnpiSMbaQaf_query, osDCeUeQUVsrMs_query, SJorGSPBuOJIym_query, xKYIkFAkavrYIz_query, XDJCuZdAHgPhMH_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FC4bc1QKIpUZfLl_23(id));
        features.FicRHrzrE7KlL30_23 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var ucQgzNDITcADiZ_query;
                    ucQgzNDITcADiZ_query=qCompressed(1.0,"&239$eJyNkVtzgjAQhf/M9lFGLqI8cok2YwWb0HF4YoJkJLUKhnihv75BOr70oT4m+53ds2dfggm8n7nsVhNqWlCKlh0KsTszJepjxBTzzZX1t5J2DaemDQnBCxz7b3mE1iiOUBxm1INaip04sq/Wd8OxbsyAH5VQXa8KGKDHgzqAogWiBVSiVbUcPmcQEuSnOIl1oW64vI/EZWABLn1TuzFcmFcX/zrdOM511wVyn5vuVUieNHr8qd/n3qkEukRp+JqjOMVpRjm0e6621eAAl3RrFMYMVt+HT3e5xp5TeAOQK35TrZL1no/G/Q7EIRPikimZEUYKsiUlHWkfI9PW+l/QfBa0/gG9B/g8aT9NOsQJXZ18kETZAIfFkKoH849NllU2XaCLd/KmOtW6QTclzyUnhb4j3aB1mvfKH+iysl4=",id);
                    var DDmHMCenFLlPvI_query;
                    DDmHMCenFLlPvI_query=qCompressed(1.0,"&2b4$eJx1kVlz2jAUhf+M+tIZPMgLy6MXmZjgBckNkBePbAmipl6QRYjz6ytIJiHT6Yu2Kx2d79wfngPWJy6HeEpKwLgUL5yFsq39cTzBY9fUs4PHl5FQwBsl1JAPHfcoQJ8bYgMULJAWeBK9auX74Qz4GLl5lCa60HZcUiXaJmKeCSLmQgKhMTWg4Rh6MQHh8zGbtbx5jdhDuPldTD68/Ky5PPAwna+WJ1FCvhkeH4difBaSpx2Zg+PF/PU/Bsg9yv27AiV5lO8IB/0zV9XTu8+IkQo4PfNWQyWc+/gFQ2xiC9vY8WfazWhujKgxKo1RZYyYMQWi7qRoFJ6RKYjiDEdJ/pXF12M8xTM8x1SrW4s7N7Gt/Lgu5c0Fri/sCTQBEz2tS3E4XYMIqKIujM1/K1caaIEUR4socVdFgDKUBCjxdxq4leIgGvqnd01cYWhi6Fu6AV4a7P6Do/Odg/A8sZp0W222590aLYpx26FXJU9M29OdJRuU5cVVBDoXW7r3UJPaGgRWN8J7Yw/CBbff0v2SiIfWW4qaKu63TcMr3fu003oOCH7FsZaaXDjQNkf4O8enqo5NNL2iTcUTWmtsAG8ISm287TKqFJeN1rWBn2a7v95a2AQ=",id);
                    annotation { "Feature Name" : "Boolean 6" }
                    booleanBodies(context, id + "FicRHrzrE7KlL30_23", { "operationType" : BooleanOperationType.SUBTRACTION, "tools" : qUnion([ucQgzNDITcADiZ_query]), "targets" : qUnion([DDmHMCenFLlPvI_query]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FicRHrzrE7KlL30_23(id));
        features.FSsAqiiK4NHJnEE_23 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFSsAqiiK4NHJnEE_23 = { "XPfgLIEGUNEI.0" : [0.008168669014440879, -0.03099759475090327, 0.321959935716971, 0.9467532940492597, -0.004052391269361829, 0.0011876953932775567], "XPfgLIEGUNEI.1" : [0.01186469587608427, -0.03100000000000001, -0.9467532940492597, 0.3219599357169711, 0.0034999999999999996, 1.0, -1.2390881971262913E-16, 1.2429974010107714], "XPfgLIEGUNEI.2" : [0.013499999999999996, -0.02750000000000001, 1.0, -3.854941057726242E-16, -0.0016353041239157238, 4.999999999999987E-4], "XPfgLIEGUNEI.3" : [0.013999999999999997, -0.02300000000000001, 0.0, -1.0, 0.0045000000000000005, -1.0, -3.8549410577262376E-16, 1.5707963267948966], "XPfgLIEGUNEI.4" : [0.018500000000000003, -3.597944987211155E-18, 2.5699607051508244E-16, 1.0, -0.023000000000000007, 0.023000000000000003], "XPfgLIEGUNEI.5" : [0.014000000000000009, 0.023, 1.0, 0.0, 0.0045000000000000005, -1.0, 0.0, 1.5707963267948963], "XPfgLIEGUNEI.6" : [-0.013499999999999996, 0.02750000000000001, -1.0, 3.854941057726242E-16, -0.027500000000000007, 4.999999999999987E-4], "XPfgLIEGUNEI.7" : [-0.013999999999999997, 0.02300000000000001, 0.0, 1.0, 0.0045000000000000005, -1.0, -3.8549410577262376E-16, 1.5707963267948966], "XPfgLIEGUNEI.8" : [-0.018500000000000003, 7.06739193916477E-18, -2.5699607051508244E-16, -1.0, -0.023000000000000003, 0.023000000000000017], "XPfgLIEGUNEI.9" : [-0.014000000000000007, -0.02300000000000001, -1.0, 0.0, 0.0045000000000000005, -1.0, 0.0, 1.5707963267948963], "XPfgLIEGUNEI.10" : [-0.013500000000000005, -0.02750000000000001, 1.0, -3.8549410577262346E-16, -5.000000000000039E-4, 0.0016353041239157325], "XPfgLIEGUNEI.11" : [-0.011864695876084274, -0.03100000000000001, 0.0, 1.0, 0.0034999999999999996, 1.0, 4.956352788505163E-16, 1.2429974010107714], "XPfgLIEGUNEI.12" : [-0.00816866901444088, -0.03099759475090327, 0.3219599357169709, -0.9467532940492597, -0.001187695393277556, 0.004052391269361829], "XPfgLIEGUNEI.13" : [0.0, -0.0325, -0.9467532940492596, -0.32195993571697124, 0.007250000000000001, -1.0, -5.981805089575192E-17, 2.4859948020215414], "XPfgLIEGUNEI.distance" : [-1.5707963267948972, 1.2429974010107703], "XPfgLIEGUNEI.12.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.11.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.10.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.7.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.6.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.9.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.8.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.1.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.2.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.3.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.0.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.4.offset" : [0.0, 0.0, 0.0, 0.0], "XPfgLIEGUNEI.5.offset" : [0.0, 0.0, 0.0, 0.0] };
                    {
                    }
                    var ZEQWmPgNWKsdXQ_query;
                    ZEQWmPgNWKsdXQ_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                    annotation { "Feature Name" : "Sketch 20" }
                    var sketch = newSketch(context, id + "FSsAqiiK4NHJnEE_23", { "sketchPlane" : qUnion([ZEQWmPgNWKsdXQ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "XPfgLIEGUNEI.0", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.1", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XPfgLIEGUNEI.2", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.3", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XPfgLIEGUNEI.4", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.5", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XPfgLIEGUNEI.6", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.7", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XPfgLIEGUNEI.8", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.9", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XPfgLIEGUNEI.10", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.11", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "XPfgLIEGUNEI.12", { "construction" : false, "index" : "0" });
                    skArc(sketch, "XPfgLIEGUNEI.13", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.13.start", "localSecond" : "XPfgLIEGUNEI.12.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.12.start", "localSecond" : "XPfgLIEGUNEI.11.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.11.start", "localSecond" : "XPfgLIEGUNEI.10.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.9.start", "localSecond" : "XPfgLIEGUNEI.8.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi4", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.3.start", "localSecond" : "XPfgLIEGUNEI.2.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi5", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.2.start", "localSecond" : "XPfgLIEGUNEI.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi6", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.10.start", "localSecond" : "XPfgLIEGUNEI.9.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi7", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.13.end", "localSecond" : "XPfgLIEGUNEI.0.start", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi8", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.5.start", "localSecond" : "XPfgLIEGUNEI.4.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi9", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.1.start", "localSecond" : "XPfgLIEGUNEI.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi10", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.4.start", "localSecond" : "XPfgLIEGUNEI.3.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi11", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.6.start", "localSecond" : "XPfgLIEGUNEI.5.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi12", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.7.start", "localSecond" : "XPfgLIEGUNEI.6.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "XPfgLIEGUNEI.coi13", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "XPfgLIEGUNEI.8.start", "localSecond" : "XPfgLIEGUNEI.7.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var hEXBffKkwoGovb_query;
                        hEXBffKkwoGovb_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var sNRZzZosGZXest_query;
                        sNRZzZosGZXest_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.distance", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(hEXBffKkwoGovb_query, sNRZzZosGZXest_query)]), "localSecond" : "XPfgLIEGUNEI.13", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.5, "labelDistance" : 3.5000000000000005E-4 * meter, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var sEmKRSIvgUiKgE_query;
                        sEmKRSIvgUiKgE_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var RvyhBhuPnPrNCt_query;
                        RvyhBhuPnPrNCt_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var oMpNEheoeexswP_query;
                        oMpNEheoeexswP_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var DUppbvYVScCjnt_query;
                        DUppbvYVScCjnt_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$n1yqwzY3ENYnR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.12.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.12", "externalMaster" : qUnion([qCoEdge(sEmKRSIvgUiKgE_query, RvyhBhuPnPrNCt_query)]), "externalSecond" : qUnion([qCoEdge(oMpNEheoeexswP_query, DUppbvYVScCjnt_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var iSrPuLQVTZMrpY_query;
                        iSrPuLQVTZMrpY_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var aZaBiwkYVHqRcM_query;
                        aZaBiwkYVHqRcM_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var zczcDmloXToQQp_query;
                        zczcDmloXToQQp_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var vwNMuBaBggiyqw_query;
                        vwNMuBaBggiyqw_query=qCompressed(1.0,"&2d9$eJx9kk1zmzAQhv+MeqzHAgPmiEFQpjFgiU5CL4wA2dbwISLkOuTXV8aZ9pBxjqt9d/fdZ/VtZ4HDhcl5b5MKVB0bGtaEUvQe9Nd7i0ADNHyifcVPF6q4GAKqqAf3xudMPo+MQBOkOI7ixHsqA5ShJECJXxAXCMlPfKDd5BlLYwrYoLiab1U7CtC/gGwACiKk3Zz5pIS8P26Bj5GXx2miE2JkchkZNzsDxI0HCYQrG4QTSVV0LGjdR0MLS+vKJUtHPf31tuLSqAHkJ8r9HyVK8jgvCANTy1R9vhuIG1LrRhPOVBLh4pDlaSWUEv3NM7awjR28xS6ucI0bzEgNBji/Xt8LEyXF8F/g13dPLghFRAvh0V/PoajbtrTEiN6UvDQM1xoCeUZZXn4s/IE/HpRY8NsY3lBjA5t44+lo/cDGd2iuTKDE+EV+Azp2VA/3QEGVovZ9NvzOfCRawVUDNunsnNYH6RP/z1pJ3qfH4zRKPpwe9qbmy29h0MMVIxdbvqNPHHo+uumIA/hEFJUq1CXQ0VD0qb2sXASfeG5B6AYHfj6/bYbcSUVW2mIMedcxteDcPekft+D8C2uH6Ag=",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.11.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.11", "externalMaster" : qUnion([qCoEdge(iSrPuLQVTZMrpY_query, aZaBiwkYVHqRcM_query)]), "externalSecond" : qUnion([qCoEdge(zczcDmloXToQQp_query, vwNMuBaBggiyqw_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var TXXJNiQktUdCHB_query;
                        TXXJNiQktUdCHB_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var jGxhPkamDfmycF_query;
                        jGxhPkamDfmycF_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var sgidwobPHqFWvc_query;
                        sgidwobPHqFWvc_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var OSsZHoNCWqYaBy_query;
                        OSsZHoNCWqYaBy_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$sRPtNGRYQPTObottomR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.10.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.10", "externalMaster" : qUnion([qCoEdge(TXXJNiQktUdCHB_query, jGxhPkamDfmycF_query)]), "externalSecond" : qUnion([qCoEdge(sgidwobPHqFWvc_query, OSsZHoNCWqYaBy_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var EdcWUserLjgUoM_query;
                        EdcWUserLjgUoM_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var QgOrjzQEMmsirt_query;
                        QgOrjzQEMmsirt_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var eqyVmYOoekBXwq_query;
                        eqyVmYOoekBXwq_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var QStAYvDmdZWRXL_query;
                        QStAYvDmdZWRXL_query=qCompressed(1.0,"&2b7$eJx9ksuSmzAQRX9GWYayeNpLjAWhMgbcIjXjbCgBsq3iISLkzDhfH8BTmcWUs5T6qvve0/qyddDhytVt79ISlS3va16HSnY+DlZ7h2IT1WJkXSnOV6aF7HdMMx/vzc+V/DZwii2UQhzFif9U7EhGkh1JgiPdIKnEWfSsHX1zacwQ77XQt/nVliHy70BtRHYRmdxcxKilul+uUQDEz+M0mQpy4GoZGddbE8W1jynGhovCkaY6Oh1Z1UV9gwvnVSieDtP0X3PEpVGN6HeSB98KkuRxfqQcjQ3X1eVuIK5pZVhohEwnERwPWZ5qOcyGwQEXPFjDBkqooAZOv2LLsFHLT/qjGFR3MxsUyogdpc9+PIeyaprCkQN50+pac6im9PSZZHnxnvSde9xruXB3Ac+MwQQLbN/9z3wXlVJr2QFeATYfCKuJaJmS5s/NDFrrkcjARo3s9OadVwcV0OD3SivRpafTOCjRnx/2ZtbLT2mywyuQDTiBNy0w9AMy66iHxEg1UzqcnmBvSj4t0s+KRfAJ2hqFm91BXC5vdp97qcwKVw6haFuuF2bbp+k/Lcz+AveV3Qs=",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.7.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.7", "externalMaster" : qUnion([qCoEdge(EdcWUserLjgUoM_query, QgOrjzQEMmsirt_query)]), "externalSecond" : qUnion([qCoEdge(eqyVmYOoekBXwq_query, QStAYvDmdZWRXL_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var HgIcHbfwONokAP_query;
                        HgIcHbfwONokAP_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var gFyohVIojfJjXl_query;
                        gFyohVIojfJjXl_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var MSMCprowlUUXCe_query;
                        MSMCprowlUUXCe_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var sPqbhRSUEFJEME_query;
                        sPqbhRSUEFJEME_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$sRPtNGRYQPTOtopC0M5R4R5R6R7R8RaRbRcRdSc.1.d$6JKlJ8wocMmC0trimOffspringC0M5R4R5R6R7R8RaRbRcRdSc$bcaCwW32zU0FR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.6.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.6", "externalMaster" : qUnion([qCoEdge(HgIcHbfwONokAP_query, gFyohVIojfJjXl_query)]), "externalSecond" : qUnion([qCoEdge(MSMCprowlUUXCe_query, sPqbhRSUEFJEME_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var QTgxLdQcxrKkkT_query;
                        QTgxLdQcxrKkkT_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var ODDurGlFQtzIyv_query;
                        ODDurGlFQtzIyv_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var eSpIrVeaAWApYG_query;
                        eSpIrVeaAWApYG_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var wxCuwDQVuCPJsr_query;
                        wxCuwDQVuCPJsr_query=qCompressed(1.0,"&2b7$eJx9kk1zmzAQhv+MeqzHAgP2EWNBmcaAV3QSemEEyLaGD1EhN3F/fWWcaQ4Z97jad3fffVZftg46XLi67l1aoarjQ8ObUMnex8Fy71BsoUZMrK/E6cK0kMOOaebjvfU5k19HTrGNUoijOPGfyh3JSLIjSVDQDZJKnMTAusm35sYM8UELfb1VbRki/wK6QmQXEePmLCYt1f1xjQIgfh6niUnIkat5ZNxsLRQ3PqYYL1wUTjTV0bFgdR8NLS6dV6F4Oprpv24rzo0aRL+TPPhWkiSP84JyNLVc1+e7gbihtWk0QaaTCIpDlqeV1Fr2N8/ggAserGEDFdTQAKdfsb1YoY4f9UcyqO9+NiiUESukz348h7Ju29KRI3nT6tJwqA0A+kyyvHxf9h19PGg5o3cB3zCDBTasfBMt/2PBRlqOgK0HktoQrVLS/rlaQWc/Ei3wokGr9OqdlgcV0OD3UivRp8fjNCoxnB72ZvbLT2mxwyuQDTiBZw4Y+gG56aiHxEQ1Uzo0Jdgza5tD+lk5Cz4RW6NwszuI8/ltNeReKrPSlWMouo7rGdj2yfynGdhfLRbdCw==",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.9.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.9", "externalMaster" : qUnion([qCoEdge(QTgxLdQcxrKkkT_query, ODDurGlFQtzIyv_query)]), "externalSecond" : qUnion([qCoEdge(eSpIrVeaAWApYG_query, wxCuwDQVuCPJsr_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var iYYPfOKSPSokuF_query;
                        iYYPfOKSPSokuF_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var iLBTTCCyFyjpBr_query;
                        iLBTTCCyFyjpBr_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var TZcCEWFwYwjOQz_query;
                        TZcCEWFwYwjOQz_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var DoopzonUWScRTM_query;
                        DoopzonUWScRTM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$sRPtNGRYQPTOleftR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.8.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.8", "externalMaster" : qUnion([qCoEdge(iYYPfOKSPSokuF_query, iLBTTCCyFyjpBr_query)]), "externalSecond" : qUnion([qCoEdge(TZcCEWFwYwjOQz_query, DoopzonUWScRTM_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var TMVuXQvXtVnuQU_query;
                        TMVuXQvXtVnuQU_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var iMZZZCidoaXxmV_query;
                        iMZZZCidoaXxmV_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var srgVWTKenAHFgc_query;
                        srgVWTKenAHFgc_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var AhuxaZoIlQTEVP_query;
                        AhuxaZoIlQTEVP_query=qCompressed(1.0,"&2b7$eJx9UluTmjAU/jOnj3UMCugjYqBMV8ATOrv2hQkkakYkNMTu2l9fxJ3uw459zLl9t3xZubC9SHPdeKyCqpGtkCIy+hyQcLpxGXFAqJ6fK3W4cKt0u+aWB2TjfO4U104yMoMMkzhJg6dyTXOarmka7tgStFEH1fKmD5zxMAfZWmWvt60VB/rvweZA1zEd2BxVb7W5FxcQIg2KJEuHhu6kGSETsXIgEQFhhEw8iHqW2Xi/4/U5bk+kdF+VkVk3oP+6SRwPCWDfaRF+K2laJMWOSehP0tbHO4FEsHqArzJ6+nN1wmZ244oueujjApdYYY0CJasnZCJgnl39w3RrQhb+nlqjztl+33dGtYePlbC+s1tCpGO+0wH/8Rzp+nQqXd3RN2suQmI92MGeaV6U79Lfg0haq8cgPCQ309HBGc4D7yErD3rMbRrjbpsXWaWt1ecHw1+JmMzA6u4//Tk0cm+RTJE4jzCBz15+aodvX5Eu0Q39IcAoCOltjvmgema5sdGwQvxB6BBkkJfjwCePFhAt11t1PL7N28LPdF56uotU00g7WrR6Gv7TaNFfdRrdbQ==",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.1.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.1", "externalMaster" : qUnion([qCoEdge(TMVuXQvXtVnuQU_query, iMZZZCidoaXxmV_query)]), "externalSecond" : qUnion([qCoEdge(srgVWTKenAHFgc_query, AhuxaZoIlQTEVP_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var BrqAkDUvwvbJzX_query;
                        BrqAkDUvwvbJzX_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var hgNtwhuDUMIQXY_query;
                        hgNtwhuDUMIQXY_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var qbXoszrNynIbrb_query;
                        qbXoszrNynIbrb_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var OVFHVydrKdjxjM_query;
                        OVFHVydrKdjxjM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.d$4Oy7g0QrCSCv0trimOffspringR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.2.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.2", "externalMaster" : qUnion([qCoEdge(BrqAkDUvwvbJzX_query, hgNtwhuDUMIQXY_query)]), "externalSecond" : qUnion([qCoEdge(qbXoszrNynIbrb_query, OVFHVydrKdjxjM_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var SwyILEjpgyPoiQ_query;
                        SwyILEjpgyPoiQ_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var fAOyzgTMwEGcqf_query;
                        fAOyzgTMwEGcqf_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var fcMPffkyaMKnJd_query;
                        fcMPffkyaMKnJd_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var MiBLmFRqXsZWCT_query;
                        MiBLmFRqXsZWCT_query=qCompressed(1.0,"&2d6$eJx9kkFzmzAQhf+MeqzHAgP2EWNBmcaAV3RS98IIkI0GjKiQmzi/vgJn2kPGOUr7dvX2e/qyddDhytVt79ISlR3va16HSl58HCz3DsUWqsXILqU4X5kWst8xzXy8tz5W8tvAKbZRCnEUJ/5TsSMZSXYkCY50g6QSZ9GzbvSteTBDvNdC36auLUPk34GuENlFxLhpxKilul+uUQDEz+M0MQU5cDU/GddbC8W1jynGCxeFI011dDqy6hL1LS6cF6F4OpjXf08rzoNqRL+TPPhWkCSP8yPlaGy5rpq7gbim1cJBI2Q6ieB4yPLU+G70ZBkccMGDNWyghApq4EaLFzVapTfvvDyogAZ/llqJS3o6jYMS/fl/S1DdTW5QKCN2lD778RzKqm0LRw7kVatrzaEyVOgzyfLincB7HnGv5ZyHC3hiDxbYsPLdB66+YtvAKKXW8vKJxEZaDp/UV6jjp4ebm5DKlLRvNyvobMDWQx2zf/6SFju8ANmAE3gm39APyKSjHhIj1Uzp0LRgzwAwOftZMQs+sFujcLM7iKZ5XfW5l8qscOUQiq7jeka3fTLfbUb3F8DH5lk=",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.3.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.3", "externalMaster" : qUnion([qCoEdge(SwyILEjpgyPoiQ_query, fAOyzgTMwEGcqf_query)]), "externalSecond" : qUnion([qCoEdge(fcMPffkyaMKnJd_query, MiBLmFRqXsZWCT_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var uALMYYWQoRiwNE_query;
                        uALMYYWQoRiwNE_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var BXaSufeuMmyqQk_query;
                        BXaSufeuMmyqQk_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var sBRwLmWqEYeJPd_query;
                        sBRwLmWqEYeJPd_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var lEfyPWuKMVseVv_query;
                        lEfyPWuKMVseVv_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$EDbOEkzy2Cl3R4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.0.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.0", "externalMaster" : qUnion([qCoEdge(uALMYYWQoRiwNE_query, BXaSufeuMmyqQk_query)]), "externalSecond" : qUnion([qCoEdge(sBRwLmWqEYeJPd_query, lEfyPWuKMVseVv_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var SfQFDkeDIwYdts_query;
                        SfQFDkeDIwYdts_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var aRvkJumzjwWdPC_query;
                        aRvkJumzjwWdPC_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var DvjFCfOUKOQVAD_query;
                        DvjFCfOUKOQVAD_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var JgydSoWxKElzTM_query;
                        JgydSoWxKElzTM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.4.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.4", "externalMaster" : qUnion([qCoEdge(SfQFDkeDIwYdts_query, aRvkJumzjwWdPC_query)]), "externalSecond" : qUnion([qCoEdge(DvjFCfOUKOQVAD_query, JgydSoWxKElzTM_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var kOLqwMxgWvYxAa_query;
                        kOLqwMxgWvYxAa_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var LVasfzLJHBSIJw_query;
                        LVasfzLJHBSIJw_query=qCompressed(1.0,"&28f$eJxtkV1v2jAUhv+MdzOJCIcA5TIfDjM0H7XTdlxFJjbgstjBMWvh19fQraLabiz7HOn4ec77LRqDh6Mwp2xK14ALI38LnhrdxkNXgcPbEuJb0YfQdcZkeDkpA0JZaU/VqRMRA+jzQQOAkjlyI3eyt9p8FO9ATFBY4SJ3Dd0Jw6zUCvPIB5iHkELoTT3ojT13mYB0fyjvtFBvmD+lzy/15A/K91aYrUjP23IRLv0Z28DXkNTwVRpRdHQGDhed638c0CWq4h81yitcragA/V7YZvfBiTltwCTLsr2OHs8HkhCfjEhAxmQSzxzNgHmDtTdovAH3BsKbAtl2RipLZnQKcFYSnFcU+oDLnrVruT1ebRJmWQgz/9/OFQmOQEHwHOfhfZ2gEuUJyuOVo9ZGbqViv9yCCf9L4j6SPbXM2PQ/UG5LM5Au9w8x3qnJy32xaOc11B16s+bIheN0Cw/L+pIEgaMLFRle8wuIHwcuo6hIVjfGG28D0rkIzsVmQeWTjhayZVbEWinRuBSLzs0cg+Qxy1YEBhcZ9LNC5KvMJ3wDpOotU43IWevUAbyRaBy77kpmrTDKjQ1AXJSrdxs5z7E=",id);
                        var pBofoEAbkhQPMZ_query;
                        pBofoEAbkhQPMZ_query=qCompressed(1.0,"&98c$eJylVV2XojgQ/TPZlz1HDwlf8ogINCqCAcemXzwBotIqKKSb1l+/QVtHe3R6dvchJ9EUVffeqlT91ZXB+I2We1cJYpDSMnunqVUWG0NwZSzoiO9KABFIs4ps4mzxRlhW5D3CiA5d9OtNuN/SAIrAw47tjPThrGf65qhnjowo0EBRZossJ+tKV5oAAQE0ZxnbN191CTAvPwIJmD3b5JiWWcWK8vRnBxjY1EPHG/GLYkvLY0gn7SLgpDoMIGwrwKoCj9nziCQbO1/BmVxnJfW2PPquIXp0lIJgYIbG08wchU4YBRRUK8qS5QmAkwYJd1Rhn41sHI390IsLxj5FkbGCVdzBGo5xglNMgxYU2yJgxfY39xJY0zl7YJBwsrFnrg57ZKzFR0Zt2E6B5O3VhTAujcB4F1iZbbz5vNqWWb546JuIzy8FIuMamxqWDZVra+mG2dgFKsiqgJGSWVgzkpOEGrAKm0SFTiZTq0hWq5lcbM0PVr6lFCdNEnR/1njgEVUsXFXKeVcDKFwXk0USWp0tbnGeg6qcndzmhxYF1mrndwqafzjpD2v6OlM+Xf29oeWCWp427L9lMaTT/cvLfiZciMpV2h3uk0weuO9fIrSQ2m6hDl8aX4SvuM25bxrlGCelAsf1sTMK72HESLnEEO0nfSSJ4W4cl9cWhFugGMPmVWCERSzpfO9gRLkVpEczOA8fwGl4IxFYtSLm3nMyfa6jsWkfqaGjoBhJv9HvnjsuY1KuOwsjf+kkhSnVM/hTKG253D2nI2pUw++EEiW+U3Ckd1ccsXPxawlvNovKbmzsttcWyT1xRILF+b8RB08QXGf+ejDqzpfpkQ5CPx08wq/x2tJAXBRrSvJi2z0deM5l4JrYNv+zvIeF39cHSCNzWOv4Sl7Fdd1V0Z0cdrj3rbzzb+SV6OX9t2ACWP1xeF6pryGKXq+sZHRPYlnAsnwtsfWNxIPV2HCWufI69Pob+08llmTOI+YraXhIZxSCDjkX6bPldL1edOVk3p4Dy6bSwZv3g+xH0e1nG8KoUeQ5TXjD97bHDPUmrhth1EwU8zk08e1EuSDjomd5xUie0BHZ8AEE4A1YjVdAsfUJY7RsUi8Bw/Ojr8QaFTgHq166mqjAjydnFJPlTL0mhXj/Cz3fG3p2xI/H8ZXRz3l2Iz/EULiKgBFXkw+8YGr64bl93n4hYogeNn+efL5SoPQH636nLhJ3Yzxs+XFCjHoqosNEsL5iwCq5h1X6I7t7zRsdX8PyXa/VqSTVi323XM3gpWW24zYB7mHzqgx8R5Ni7TRqZ4x+sIqVxYq2IBJ/yQU6VeRkGkVLMbDNd22nqSe33wPDHe08e+W03ZIph3CJdcNUE/6/Q/mOw3t8mtrKEvxUHkpTHayHojDjxJsyD/yhE/4DhyLF8Q==",id);
                        var PotxtouDBLayDc_query;
                        PotxtouDBLayDc_query=qCompressed(1.0,"&300$eJx9ksFymzAQhl9GPcZjgQH7iIWgJDFgiU7iXBgBstEYEBVyHefpK+NMe8g4Bx2k/Xf317f7Y+2A7Ymry8alJShb3te8DpXsfIjmG4dCC9RiZF0pDiemhewDppkPN9bXSH4ZOIU2SEkcxYn/XAQ4w0mAE7SjKyCVOIietaNvTYUZ4L0W+nLNWjOA/13oAuAgwsZNI0Yt1e1xCRDBfh6niQnIgaupZVyvLRDXPqQQzlwQjjTV0X7Hqi7qj7BwzkLxdDDdf1+/OBWqAX3COfpZ4CSP8x3lYDxyXTU3A3FNq5kDRpLpJCK7bZanxnejr5aJQ1zikSVZkZJUpCbcaOGsBu7jU/u4PMtq06G5VqJL9/txUKI//E9B1c3kCoQyYjvps18voayOx8KRA37X6lRzUhkq9AVnefFJ4HMeca/lNA+XwCt7YhGbLHz3jqsHaBsYpdRadt9IbKDl8E18AVq+v/tzM6QyxcePi4Va+y6eB+iZswSL9OId5luFKPpztyKzX9+kxbZnglfEQZ7ZhNBH+KqjHhAj1Uzp0KRAz6AyG+FnxST4QnkJwlWwFU3zvuhzL5VZ4cohFG3L9QR5/WwWc4L8F37a8nw=",id);
                        skConstraint(sketch, "XPfgLIEGUNEI.5.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "XPfgLIEGUNEI.13", "localSecondOffset" : "XPfgLIEGUNEI.5", "externalMaster" : qUnion([qCoEdge(kOLqwMxgWvYxAa_query, LVasfzLJHBSIJw_query)]), "externalSecond" : qUnion([qCoEdge(pBofoEAbkhQPMZ_query, PotxtouDBLayDc_query)]), "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "halfSpace2" : DimensionHalfSpace.RIGHT, "halfSpace3" : DimensionHalfSpace.LEFT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    skSetInitialGuess(sketch, initialGuessFSsAqiiK4NHJnEE_23);
                    skSolve(sketch);
                }
            };
        try(features.FSsAqiiK4NHJnEE_23(id));
        features.F7aDKpUhD1vIQ6p_23 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RTvaPaRRjxQkmF_query;
                    RTvaPaRRjxQkmF_query = qSketchRegion(id + "FSsAqiiK4NHJnEE_23", true);
                    annotation { "Feature Name" : "Extrude 21" }
                    extrude(context, id + "F7aDKpUhD1vIQ6p_23", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([RTvaPaRRjxQkmF_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(1.4 * millimeter), 'expression' : "1.4 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F7aDKpUhD1vIQ6p_23(id));
        features.FTHR0rlW5amC5Mn_24 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var JLRglCTUUTeOvQ_query;
                    JLRglCTUUTeOvQ_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbY50GwceRR9RMFWySjmMvTJCIaYXQEKb47wsy00tnPO5+u9/rKfDgrZXmtvMYciBXjSgzVbTCKl1Fwgof7Zz/CL/VkqEpJJSsSexv0wjvcRzhODyyJWijClWJa+O74UtPLEBWVtnb8BUIwH8DcwFHa8wyuKjGajMuFxBS7HOSxD2ga2nukiQPHCC5jxhCkxmsOrOp9YdD3j/bpaEp+lFGJnWv/j3EuRPlwF4xDzcpjjnhRyah+ZL2dBkNkJydBqLdtppH3ZlV3iHT1upy8Exd6tEZndMFFTSjJ5qzZ+RMpmB1/QB34SrP9sGBB303F0vdcNaHD5LoOB6F2RhsCSu/clZeUXBUZmV3SJGucWdNm0ua9U2yA97zdHj8BS2Xjx8=",id);
                    var CLKdjraQXBNtVv_query;
                    CLKdjraQXBNtVv_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbY50GwceRR9RMFWySjmMvTJCIaYXQEKb47wsy00tnPO5+u9/rKfDgrZXmtvMYciBXjSgzVbTCKl1Fwgof7Zz/CL/VkqEpJJSsSexv0wjvcRzhODyyJWijClWJa+O74UtPLEBWVtnb8BUIwH8DcwFHa8wyuKjGajMuFxBS7HOSxD2ga2nukiQPHCC5jxhCkxmsOrOp9YdD3j/bpaEp+lFGJnWv/j3EuRPlwF4xDzcpjjnhRyah+ZL2dBkNkJydBqLdtppH3ZlV3iHT1upy8Exd6tEZndMFFTSjJ5qzZ+RMpmB1/QB34SrP9sGBB303F0vdcNaHD5LoOB6F2RhsCSu/clZeUXBUZmV3SJGucWdNm0ua9U2yA97zdHj8BS2Xjx8=",id);
                    annotation { "Feature Name" : "Delete part 1" }
                    deleteBodies(context, id + "FTHR0rlW5amC5Mn_24", { "compositePartOption" : CompositePartDeleteOptions.DELETE, "entities" : qUnion([JLRglCTUUTeOvQ_query]), "nonCompositeEntities" : qUnion([CLKdjraQXBNtVv_query]), "asVersion" : FeatureScriptVersionNumber.V2455_CURVE_PATTERN_FACE_SELECTION_TOOLTIP });
                }
            };
        try(features.FTHR0rlW5amC5Mn_24(id));
        features.Fpjj3tit3RTz2wa_24 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yXZglWtjTKXfPZ_query;
                    yXZglWtjTKXfPZ_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4R5R6R7S7$isStartFR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    var DnWJwvTnVjuMto_query;
                    DnWJwvTnVjuMto_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsSOtGfYacmGnk1_5wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$sRPtNGRYQPTOrightR4R5R6R7S7$isStartTR8CbA1S11.9$FoGaYoAaUWFockk_5opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 18" }
                    chamfer(context, id + "Fpjj3tit3RTz2wa_24", { "entities" : qUnion([yXZglWtjTKXfPZ_query, DnWJwvTnVjuMto_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fpjj3tit3RTz2wa_24(id));
        features.FUQemJ9bBkn9MkU_24 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var hWIaWTVhXVjfkw_query;
                    hWIaWTVhXVjfkw_query=qCompressed(1.0,"&28f$eJxtkd1y2jAQRl9me9MZPMgYCJfGlqkg/onk0nLlEZYAQS07smhCnr6CtBk67Y1G2p1ZnbPfp/kYns7SXNIp24KQRv2UIjFtEw1dBQ3vS1jsZR8i1xnT4fVkHKS2yl7KSyfnHPDHgwWA4wV2Iw+qt615Lz5ARHFYkjxzjbaThlvVaiLmPhARIoaQN/WQN/bcZQLJ6bl4aKV+JWKdfDtWk98onxtp9jJ52xfLcOXP+A69hLRCL8rIvGMzeL7q3P4TwFa4jL5UOCtJuWES+pO09eGdkwhWg07DenkkbDeka+rTEQ3omE6imaMZcG+w9Qa1NxDeQHpTUE1nlLZ0xqZA0oKSrGTIB6F63mzV/nyzibnlIUr9fzs3JDSCnJIFycLHKsYFzmKcRRtH3Rq1V5r/cAum4g+J+0j1zHJjk/9AuS3NIFmdniJy0JPjY75sFhVqO/xqzVlIx+kWHhbVNQmKRlcqOrzlF1A/ClxG8zze3BnvvB0kCxm85bslU+t2vlQNtzJqtZa1SzHv3MwxxF/TdENRcJXB30tM/5b5gK9B6d5yXcuMN04d0J1E7djbruDWSqPd2ACivNj8Auimz48=",id);
                    annotation { "Feature Name" : "Chamfer 23" }
                    chamfer(context, id + "FUQemJ9bBkn9MkU_24", { "entities" : qUnion([hWIaWTVhXVjfkw_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FUQemJ9bBkn9MkU_24(id));
        return context;
    }, millimeter, {});
