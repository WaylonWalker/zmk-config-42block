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
        features.FEM98VXvADy5i88_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFEM98VXvADy5i88_0 = { "DUzyZOCtjnuh" : [0.0, 0.0, 1.0, 0.0, 0.006125, -1.0] };
                    {
                    }
                    var DbOLHOhkBZGuIO_query;
                    DbOLHOhkBZGuIO_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FEM98VXvADy5i88_0", { "sketchPlane" : qUnion([DbOLHOhkBZGuIO_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "DUzyZOCtjnuh", { "construction" : false, "index" : "0" });
                    {
                        var bEhkZKtaxiDZll_query;
                        bEhkZKtaxiDZll_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "DUzyZOCtjnuh.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "DUzyZOCtjnuh.center", "externalSecond" : qUnion([bEhkZKtaxiDZll_query]) });
                    }
                    {
                        skConstraint(sketch, "nwSal4nQokl6", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "DUzyZOCtjnuh", "length" : { 'value' : try(12.25 * millimeter), 'expression' : "12.25 mm" }.value, "labelRatio" : 1.4170649958611592, "labelAngle" : 0.42792644885231385 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFEM98VXvADy5i88_0);
                    skSolve(sketch);
                }
            };
        try(features.FEM98VXvADy5i88_0(id));
        features.FMeImIfC2cCvJdT_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var UFeKfSIWLKosyl_query;
                    UFeKfSIWLKosyl_query = qSketchRegion(id + "FEM98VXvADy5i88_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "FMeImIfC2cCvJdT_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([UFeKfSIWLKosyl_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(1.2 * millimeter), 'expression' : "1.2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FMeImIfC2cCvJdT_0(id));
        features.F09Jd1OdhnVJaiu_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF09Jd1OdhnVJaiu_1 = { "UgM6uYNg0wyf" : [0.0, 0.0, 1.0, 0.0, 0.005125, -1.0] };
                    {
                    }
                    var IXaxtEqCJzogUO_query;
                    IXaxtEqCJzogUO_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "F09Jd1OdhnVJaiu_1", { "sketchPlane" : qUnion([IXaxtEqCJzogUO_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "UgM6uYNg0wyf", { "construction" : false, "index" : "0" });
                    {
                        var pceSaTSvsfwgSg_query;
                        pceSaTSvsfwgSg_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "UgM6uYNg0wyf.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "UgM6uYNg0wyf.center", "externalSecond" : qUnion([pceSaTSvsfwgSg_query]) });
                    }
                    {
                        skConstraint(sketch, "yoaJ3aSWuoMt", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "UgM6uYNg0wyf", "length" : { 'value' : try(10.25 * millimeter), 'expression' : "10.25 mm" }.value, "labelRatio" : 2.9835600288955977, "labelAngle" : 0.25490386192054265 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessF09Jd1OdhnVJaiu_1);
                    skSolve(sketch);
                }
            };
        try(features.F09Jd1OdhnVJaiu_1(id));
        features.F9HjijNrDTy9P8o_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var NAVkpIyDGoGFqG_query;
                    NAVkpIyDGoGFqG_query = qSketchRegion(id + "F09Jd1OdhnVJaiu_1", true);
                    var zjOGmRcKNNbZRt_query;
                    zjOGmRcKNNbZRt_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "F9HjijNrDTy9P8o_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([NAVkpIyDGoGFqG_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([zjOGmRcKNNbZRt_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F9HjijNrDTy9P8o_1(id));
        features.FLrS683KH2Sicop_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFLrS683KH2Sicop_1 = { "ZecDdiIjaVKs.bottom" : [5.471375613213564E-19, -0.0032500000000000003, -1.0, -1.2246467991473532E-16, -0.0032500000000000003, 0.00325], "ZecDdiIjaVKs.top" : [-4.836348334105001E-22, 0.0032500000000000003, -1.0, -1.2246467991473532E-16, -0.003249999999999999, 0.0032500000000000007], "ZecDdiIjaVKs.left" : [0.0032500000000000003, -3.9491781119844074E-6, -1.8369701987210297E-16, 1.0, -0.003246050821888015, 0.003253949178111985], "ZecDdiIjaVKs.right" : [-0.0032500000000000003, -3.949178111985203E-6, -1.8369701987210297E-16, 1.0, -0.0032460508218880154, 0.0032539491781119847], "ZecDdiIjaVKs.middle" : [0.0, 0.0] };
                    {
                    }
                    var tOrKsxenRRrREQ_query;
                    tOrKsxenRRrREQ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "FLrS683KH2Sicop_1", { "sketchPlane" : qUnion([tOrKsxenRRrREQ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "ZecDdiIjaVKs.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ZecDdiIjaVKs.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ZecDdiIjaVKs.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ZecDdiIjaVKs.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "ZecDdiIjaVKs.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "ZecDdiIjaVKs.middle", "localEntity1" : "ZecDdiIjaVKs.top.start", "localEntity2" : "ZecDdiIjaVKs.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "ZecDdiIjaVKs.middle", "localEntity1" : "ZecDdiIjaVKs.top.end", "localEntity2" : "ZecDdiIjaVKs.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.top", "localSecond" : "ZecDdiIjaVKs.left" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.bottom", "localSecond" : "ZecDdiIjaVKs.top" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.left", "localSecond" : "ZecDdiIjaVKs.right" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.top" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.bottom.start", "localSecond" : "ZecDdiIjaVKs.left.start" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.bottom.end", "localSecond" : "ZecDdiIjaVKs.right.start" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.top.start", "localSecond" : "ZecDdiIjaVKs.left.end" });
                    }
                    {
                        skConstraint(sketch, "ZecDdiIjaVKs.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.top.end", "localSecond" : "ZecDdiIjaVKs.right.end" });
                    }
                    {
                        var RvBEABXYvobgBw_query;
                        RvBEABXYvobgBw_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "ZecDdiIjaVKs.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.middle", "externalSecond" : qUnion([RvBEABXYvobgBw_query]) });
                    }
                    {
                        skConstraint(sketch, "22223OIupxvO", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.left", "localSecond" : "ZecDdiIjaVKs.bottom" });
                    }
                    {
                        skConstraint(sketch, "jtEzqLjd82z8", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "ZecDdiIjaVKs.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.06052340885997404, "labelDistance" : 0.00468635132699787 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFLrS683KH2Sicop_1);
                    skSolve(sketch);
                }
            };
        try(features.FLrS683KH2Sicop_1(id));
        features.FrmQCSWkSQmzv6v_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var NuywxXbxuTUgfJ_query;
                    NuywxXbxuTUgfJ_query = qSketchRegion(id + "FLrS683KH2Sicop_1", true);
                    var iCsMKxOdllTdXL_query;
                    iCsMKxOdllTdXL_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FrmQCSWkSQmzv6v_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([NuywxXbxuTUgfJ_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([iCsMKxOdllTdXL_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FrmQCSWkSQmzv6v_1(id));
        features.FMeST9OkZX7rKhm_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFMeST9OkZX7rKhm_1 = { "GvQbDOgr4qvS" : [0.0, 0.0, 1.0, 0.0, 0.002, -1.0] };
                    {
                    }
                    var gylIrFZvMSneRD_query;
                    gylIrFZvMSneRD_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "FMeST9OkZX7rKhm_1", { "sketchPlane" : qUnion([gylIrFZvMSneRD_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "GvQbDOgr4qvS", { "construction" : false, "index" : "0" });
                    {
                        var kvVLJRhOFuIxbT_query;
                        kvVLJRhOFuIxbT_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "GvQbDOgr4qvS.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "GvQbDOgr4qvS.center", "externalSecond" : qUnion([kvVLJRhOFuIxbT_query]) });
                    }
                    {
                        skConstraint(sketch, "D4vYWrHLAyzn", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "GvQbDOgr4qvS", "length" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "labelRatio" : 8.542973147645062, "labelAngle" : -0.010669434923502618 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFMeST9OkZX7rKhm_1);
                    skSolve(sketch);
                }
            };
        try(features.FMeST9OkZX7rKhm_1(id));
        features.F9Zdv4LfJM0mxi9_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var ideLFKWnhekCgy_query;
                    ideLFKWnhekCgy_query = qSketchRegion(id + "FMeST9OkZX7rKhm_1", true);
                    var xUskLmaKgUZrvP_query;
                    xUskLmaKgUZrvP_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "F9Zdv4LfJM0mxi9_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ideLFKWnhekCgy_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([xUskLmaKgUZrvP_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F9Zdv4LfJM0mxi9_1(id));
        features.FYvpupXI1uTNIqj_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var lEUiIrWlZxSMBV_query;
                    lEUiIrWlZxSMBV_query=qCompressed(1.0,"&2c0$eJx9UluTmjAU/jOnjzqGi8ojQnCpCpow3eoLAyRqqhg2ZOnaX9+A3U4vM/tAhuSc73aSTwsXdq9c3TcuLYFxJTrOIiVr3womG5dMzDqlyAIm2qIuxem10ELewkIXPtpY/1eye8MpsiEl8TJO/HUe4i1OQpwEe+qBVOIkbsW19Z2enhbAb1roe49aFIB/b6gDOFxi4+ksWi3V43AOAcF+FqeJKciGq0EyZgsLYuYjitB4CtFa0encXj1ZVFSyydF3oXjaGPWXPuhAxICucBY85TjJ4mxPObQXrqvzw0DMaGWIDrwKmYi/FV9WbSm1lvUwEpdMyYzMiUdKUhFGOB0he2yDls0HdQeu/Kg/aHDBzOasiRvMTPjID3DfRGcgWqoLpTPiBdUjoweRqncBfb7QXf2jm3Y5kg1+0+qVcVL1U/K3+cDgElQ8tAbsCPHxzMBLKa+8uMlm8fgxIAeCdLsf/KH+ZolFbOL46G/H7w5GHKINp5mXXg5fZ2p1rnP0K0sFy25XhulJOS8d/ddBj0VHiLwD65z18fNmUr8Jrwebt0Cf8TZ7N/6n4sjyxiPLMp8NptODOMkwoTjIfgLPpNu2",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FYvpupXI1uTNIqj_1", { "entities" : qUnion([lEUiIrWlZxSMBV_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FYvpupXI1uTNIqj_1(id));
        features.FSIeOGWdiVMsA7c_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qGhiWWmsaYJrrO_query;
                    qGhiWWmsaYJrrO_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLrS683KH2Sicop_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$ZecDdiIjaVKstopC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FrmQCSWkSQmzv6v_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var efXhAQTBUVDPBm_query;
                    efXhAQTBUVDPBm_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLrS683KH2Sicop_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$ZecDdiIjaVKstopC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FrmQCSWkSQmzv6v_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var PziRiwrBKOyzdk_query;
                    PziRiwrBKOyzdk_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLrS683KH2Sicop_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$ZecDdiIjaVKsbottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FrmQCSWkSQmzv6v_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var AzqftcJdIwYgBU_query;
                    AzqftcJdIwYgBU_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLrS683KH2Sicop_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$ZecDdiIjaVKsbottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FrmQCSWkSQmzv6v_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FSIeOGWdiVMsA7c_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([qGhiWWmsaYJrrO_query, efXhAQTBUVDPBm_query, PziRiwrBKOyzdk_query, AzqftcJdIwYgBU_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FSIeOGWdiVMsA7c_1(id));
        features.FgntjGDRQEDIRNR_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var JxRAcPVThafgMe_query;
                    JxRAcPVThafgMe_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromA2C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR5C7S4$FACER7R8S7$isStartFR9CcA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRcS8$CAP_FACEC0M5R1A1M2R2R3R4A1C0M5R5R6R7R8R9CcA1S11.-e$F09Jd1OdhnVJaiu_1RcRdReSc$UgM6uYNg0wyfR5R14R7R8R9CcA1S11.-17$F9HjijNrDTy9P8o_1RcSa$SWEPT_FACER5R6R7R8R9CcA1S-1d.7.9$booleanopBooleanRcS9$INTERSECT",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "FgntjGDRQEDIRNR_1", { "entities" : qUnion([JxRAcPVThafgMe_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FgntjGDRQEDIRNR_1(id));
        features.FjXI17LvzP4vafX_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var UjjhjFbewfvEhU_query;
                    UjjhjFbewfvEhU_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4R5R6R7S7$isStartFR8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FjXI17LvzP4vafX_1", { "entities" : qUnion([UjjhjFbewfvEhU_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FjXI17LvzP4vafX_1(id));
        features.FkKKIip8bxWwtk7_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var bGcDNptJvXAOVi_query;
                    bGcDNptJvXAOVi_query=qCompressed(1.0,"&28e$eJxtUl1z4iAU/TPsYzuS1pg8RkIsbhPtJe3WfcmgoOJqyCKxzf76JepsZ9p9g3PnfNwD38ZD9NQq2+UhX6LlXtVSycyaQ4LJIB96TCqrT1cs8FjIcYCkPorDUm9a4bSpU+FEgvPg66TsGsXxHZoBm7AieaxSOqdFSguy4DEyVm90LfbHq5lAqnbadT1rLBD9d+H3iKYT6tNs9dEZewEjRIAmJZsVfmAaZc+WTI4DxGSCOca3IcpoHkcvr6ck7YY6iqrBm7Zq1nj33/3aZyGJ+HdakoeKFiUrF1yh4y/lVttLACb5CqXPf7qfM+J2dbuFkEQ+UZYQChHEfIT0kTthXQaCXI1jlOWKHdiaBCtymsqyGpiGvjvbSgWyj57Mq16hXxyCvj24g3sYXqqAEEa99ofgzRplg3gq8Uxu65ep0G2FQYKCtU/3vMnDdlFsBm/d2lPx8BMXRyiLH3Z6V9i07OJ5ZHqy75v/oPPynOOT4w1WtyO/xdKYvRK1acaXg2fFiBUlBU5J+fFlWO1MgiH4T3JfxaZ2u0kKTzRlUECFTUO24rBW9hxi/Oi/RNU/8F+uYtDB",id);
                    var OOoyLTMjIQncJW_query;
                    OOoyLTMjIQncJW_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR5R6R7R8S7$isStartFR9CcA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FjXI17LvzP4vafX_1opChamferRcSa$BLEND_EDGE",id);
                    annotation { "Feature Name" : "Fillet 8" }
                    fillet(context, id + "FkKKIip8bxWwtk7_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([bGcDNptJvXAOVi_query, OOoyLTMjIQncJW_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FkKKIip8bxWwtk7_1(id));
        features.FpqHelkhwKpo35K_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFpqHelkhwKpo35K_1 = { "4KDI0SfH6eod" : [0.0, 0.0, 1.0, 0.0, 0.00425, -1.0], "KbSxt4G3FGKF" : [0.1303697568259337, 0.1303697568259338] };
                    {
                    }
                    var qQiuCtKsHGlhZy_query;
                    qQiuCtKsHGlhZy_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F09Jd1OdhnVJaiu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$UgM6uYNg0wyfR4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$F9HjijNrDTy9P8o_1opExtrudeRbS8$CAP_FACE",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "FpqHelkhwKpo35K_1", { "sketchPlane" : qUnion([qQiuCtKsHGlhZy_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "4KDI0SfH6eod", { "construction" : false, "index" : "0" });
                    {
                        var aBKWUtgGFVxqAz_query;
                        aBKWUtgGFVxqAz_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "4KDI0SfH6eod.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "4KDI0SfH6eod.center", "externalSecond" : qUnion([aBKWUtgGFVxqAz_query]) });
                    }
                    {
                        var SjowSHBPatTBxD_query;
                        SjowSHBPatTBxD_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F09Jd1OdhnVJaiu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$UgM6uYNg0wyfR4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$F9HjijNrDTy9P8o_1opExtrudeRbS8$CAP_FACE",id);
                        var vqFqjHRhHmhspC_query;
                        vqFqjHRhHmhspC_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F09Jd1OdhnVJaiu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$UgM6uYNg0wyfR4R5R6R7S7$isStartFR8CbA1S11.9$F9HjijNrDTy9P8o_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "KbSxt4G3FGKF", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(SjowSHBPatTBxD_query, vqFqjHRhHmhspC_query)]), "localSecond" : "4KDI0SfH6eod", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -2.851480673464691, "labelDistance" : 1.4432167586761002E-4 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFpqHelkhwKpo35K_1);
                    skSolve(sketch);
                }
            };
        try(features.FpqHelkhwKpo35K_1(id));
        features.FEdu8siGmu86qQr_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var uYhjLitVaCQRKl_query;
                    uYhjLitVaCQRKl_query = qSketchRegion(id + "FpqHelkhwKpo35K_1", true);
                    var eWvecLPwzkdzZq_query;
                    eWvecLPwzkdzZq_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 7" }
                    extrude(context, id + "FEdu8siGmu86qQr_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([uYhjLitVaCQRKl_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([eWvecLPwzkdzZq_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FEdu8siGmu86qQr_1(id));
        features.F5VSVjT8ja3HDEE_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var lmrzMtNEvrkjYo_query;
                    lmrzMtNEvrkjYo_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FpqHelkhwKpo35K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$4KDI0SfH6eodR4R5R6R7S7$isStartFR8CbA1S11.9$FEdu8siGmu86qQr_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 7" }
                    chamfer(context, id + "F5VSVjT8ja3HDEE_1", { "entities" : qUnion([lmrzMtNEvrkjYo_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F5VSVjT8ja3HDEE_1(id));
        features.FDeUuHNRpe9TqNr_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var sDXQnSPcIwDGDG_query;
                    sDXQnSPcIwDGDG_query=qCompressed(1.0,"&22a$eJxlkN1y2jAQhV9me5kMMvjv0tgyOBRDJLUdrjzCUkAJWEaWS/32kfFMO5PeabVzzvnOflv68NpLM2x9egQhjfotRW70NfHS2TagyAOhOn49qlPPrdJNxi1P0Nb7f8OGVlI0hx0pVkWZfK8yvMdlhsv0QGPQRp1Uwy9dgpyxTznIxio7jKolB/x3oAvA2Qo7mrPqrDbTZwQpwQkrdqVb6FaaR2Qhlh4UIkEUoecA8ln8ItBOnJufL1z1FborI3etS7+NFR9GAugGs3Rd4ZIV7EAldB/S1ucJoBC0hh+nbdAfytPsPrwRPw0dUZ6kmIQkoiGojlpubE7itJ6CY8jj9bt6L03Ghngf6QrpFv+xpheS1CN6sq9Gh7E4QeP1iEfmZDGdgvgkGL3/GT5JyNvbWl4+zvdNq+f+pkKkJoJIR7fYZMWMvq0DqYWTosUXLQohx6KPOrW69lFwezWj2N2b/sJ79uD4kviExHPoWhy1vkje6HY5PZwqhqJkmFCcsk+og7CV",id);
                    annotation { "Feature Name" : "Chamfer 8" }
                    chamfer(context, id + "FDeUuHNRpe9TqNr_1", { "entities" : qUnion([sDXQnSPcIwDGDG_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FDeUuHNRpe9TqNr_1(id));
        features.FdO5lG1Fty2ENGQ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFdO5lG1Fty2ENGQ_1 = { "dSqfBbUyD8OH" : [-4.8985871965894155E-20, 0.0075, 1.0, 0.0, 0.004125, -1.0] };
                    {
                    }
                    var hTbgvOlZnkHHfY_query;
                    hTbgvOlZnkHHfY_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "FdO5lG1Fty2ENGQ_1", { "sketchPlane" : qUnion([hTbgvOlZnkHHfY_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "dSqfBbUyD8OH", { "construction" : false, "index" : "1" });
                    {
                        var TqJZdKikxiSZwN_query;
                        TqJZdKikxiSZwN_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "dSqfBbUyD8OH.centerSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "dSqfBbUyD8OH.center", "externalSecond" : qUnion([TqJZdKikxiSZwN_query]) });
                    }
                    {
                        var luZUbcRgnIynVk_query;
                        luZUbcRgnIynVk_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLrS683KH2Sicop_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$ZecDdiIjaVKsmiddle",id);
                        skConstraint(sketch, "OVaVJXN3LD2P", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([luZUbcRgnIynVk_query]), "localSecond" : "dSqfBbUyD8OH.center", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(7.5 * millimeter), 'expression' : "7.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3514500560158862, "labelDistance" : 0.009198118806019388 * meter });
                    }
                    {
                        skConstraint(sketch, "QzF3DxsWbexr", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "dSqfBbUyD8OH", "length" : { 'value' : try(8.25 * millimeter), 'expression' : "8.25 mm" }.value, "labelRatio" : 2.608038253934696, "labelAngle" : 0.7110332473004759 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFdO5lG1Fty2ENGQ_1);
                    skSolve(sketch);
                }
            };
        try(features.FdO5lG1Fty2ENGQ_1(id));
        features.Fk9A3Yxg4JC8a70_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var deHZXppRnDYEee_query;
                    deHZXppRnDYEee_query = qSketchRegion(id + "FdO5lG1Fty2ENGQ_1", true);
                    var iJHsNWOXVuFklB_query;
                    iJHsNWOXVuFklB_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 8" }
                    extrude(context, id + "Fk9A3Yxg4JC8a70_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([deHZXppRnDYEee_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(2.7 * millimeter), 'expression' : "2.7 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([iJHsNWOXVuFklB_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fk9A3Yxg4JC8a70_1(id));
        features.FJt3JlhmukTbV6i_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFJt3JlhmukTbV6i_1 = { "xLf7oNcc5Az1" : [0.0, 0.0070999999999999995, 1.0, 0.0, 0.0017500000000000003, -1.0] };
                    {
                    }
                    var xHKDHJBcoVsUNG_query;
                    xHKDHJBcoVsUNG_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 9" }
                    var sketch = newSketch(context, id + "FJt3JlhmukTbV6i_1", { "sketchPlane" : qUnion([xHKDHJBcoVsUNG_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "xLf7oNcc5Az1", { "construction" : false, "index" : "1" });
                    {
                        var yZTTJCXZMbFrgU_query;
                        yZTTJCXZMbFrgU_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdO5lG1Fty2ENGQ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$dSqfBbUyD8OHR4R5R6R7S7$isStartTR8CbA1S11.9$Fk9A3Yxg4JC8a70_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "xLf7oNcc5Az1.centerSnap0", { "constraintType" : ConstraintType.CONCENTRIC, "index" : "1", "name" : "", "localFirst" : "xLf7oNcc5Az1.center", "externalSecond" : qUnion([yZTTJCXZMbFrgU_query]) });
                    }
                    {
                        skConstraint(sketch, "YGj8RUCbxP6c", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "xLf7oNcc5Az1", "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "labelRatio" : 3.6550014720056723, "labelAngle" : 0.041693986748595355 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFJt3JlhmukTbV6i_1);
                    skSolve(sketch);
                }
            };
        try(features.FJt3JlhmukTbV6i_1(id));
        features.FuTw6rqvsz02X0H_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ypfoQfoBxCypWg_query;
                    ypfoQfoBxCypWg_query = qSketchRegion(id + "FJt3JlhmukTbV6i_1", true);
                    var SvslSaKLhjmBvx_query;
                    SvslSaKLhjmBvx_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 9" }
                    extrude(context, id + "FuTw6rqvsz02X0H_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ypfoQfoBxCypWg_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([SvslSaKLhjmBvx_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FuTw6rqvsz02X0H_1(id));
        features.Fxq4Pk35lZTdE9a_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var OoVZSUsOXGxZJw_query;
                    OoVZSUsOXGxZJw_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhC0M5R4R5R6R7R8CbA1S11.-d$F09Jd1OdhnVJaiu_1RbRcRdSc$UgM6uYNg0wyfR4C6S4$FACER6R7R8CbA1S11.9$FgntjGDRQEDIRNR_1opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 11" }
                    fillet(context, id + "Fxq4Pk35lZTdE9a_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([OoVZSUsOXGxZJw_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value });
                }
            };
        try(features.Fxq4Pk35lZTdE9a_1(id));
        features.FlsU03M4w5vTbj2_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var oefhbqwqXAudfe_query;
                    oefhbqwqXAudfe_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdO5lG1Fty2ENGQ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$dSqfBbUyD8OHR4R5R6R7S7$isStartFR8CbA1S11.9$Fk9A3Yxg4JC8a70_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 9" }
                    chamfer(context, id + "FlsU03M4w5vTbj2_1", { "entities" : qUnion([oefhbqwqXAudfe_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FlsU03M4w5vTbj2_1(id));
        features.FS7eBxBR5ctHyQ8_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var UjPoTHXvmiPWUA_query;
                    UjPoTHXvmiPWUA_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FJt3JlhmukTbV6i_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xLf7oNcc5Az1R4R5R6R7S7$isStartFR8CbA1S11.9$FuTw6rqvsz02X0H_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 10" }
                    chamfer(context, id + "FS7eBxBR5ctHyQ8_1", { "entities" : qUnion([UjPoTHXvmiPWUA_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FS7eBxBR5ctHyQ8_1(id));
        features.FyTHTceFNhTtQLs_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VyyujassQvzaZI_query;
                    VyyujassQvzaZI_query=qCompressed(1.0,"&22a$eJxlUNtSozAYfpnspU5DS4FLCKGla6Em0Z1eMSmJNFoJhqDy9hvKzI66d/9hvuOvxAf3gzTj3qcnIKRR71JkRr/GHlq4G/SAUD1/Palm4FbpNuWWx3Dv/f9hYycpXIKS5Ju8iO+qFB9wkeICHWkEtFGNavmlj+GVmAPZWmXHCZVwgP8tdAVwusHOzVn1Vpv5GAJEcMzysnAP3UlzlcxF4oFcxJBCeLsG2SLaCViKc/u442qo4Icysuyc+tsU8UokAP2NGdpWuGA5O1IJ+hdp6/NsIBe0Bg/Nfj0ci2bxMT4RHwXOURYjTAISkgjVs1oEsmj7rJ4Lk7IxOoS6grrDn9YMQpLaxaN/8IFVE9DlXRM4lUY8siSruQHik/V3yhsJMlH6lw3M7OjhYnNfQVITQaQzJejbU3J6GNOw3DooXE1YGgDVU8uNzb7QQNfESxQvj5/NaodCHiwmnqnC+HA19EP6BorbwAU6aX2RvNVdMg8OE4G8YJhQjNhf+5qvSw==",id);
                    annotation { "Feature Name" : "Chamfer 12" }
                    chamfer(context, id + "FyTHTceFNhTtQLs_1", { "entities" : qUnion([VyyujassQvzaZI_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.75 * millimeter), 'expression' : "0.75 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FyTHTceFNhTtQLs_1(id));
        features.FEsXgwRxrEDi3dd_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var cbSBzgtzOStekM_query;
                    cbSBzgtzOStekM_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromA2C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdO5lG1Fty2ENGQ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$dSqfBbUyD8OHR5C7S4$FACER7R8S7$isStartFR9CcA1S11.9$Fk9A3Yxg4JC8a70_1opExtrudeRcS8$CAP_FACEC0M5R1A1M2R2R3R4A1C0M5R5R6R7R8R9CcA1S11.-e$FJt3JlhmukTbV6i_1RcRdReSc$xLf7oNcc5Az1R5R14R7R8R9CcA1S11.-17$FuTw6rqvsz02X0H_1RcSa$SWEPT_FACER5R6R7R8R9CcA1S-1d.7.9$booleanopBooleanRcS9$INTERSECT",id);
                    annotation { "Feature Name" : "Chamfer 11" }
                    chamfer(context, id + "FEsXgwRxrEDi3dd_1", { "entities" : qUnion([cbSBzgtzOStekM_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FEsXgwRxrEDi3dd_1(id));
        features.FrjLC5WzPQBzgyl_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFrjLC5WzPQBzgyl_1 = { "VSN5klIweAEY" : [0.0, 0.0, 1.0, 0.0, 0.0025, -1.0] };
                    {
                    }
                    var ciLhLHGTYRDaky_query;
                    ciLhLHGTYRDaky_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromA2C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR5C7S4$FACER7R8S7$isStartTR9CcA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRcS8$CAP_FACEC0M6R1A1M2R2R3R4A1C0M5R5R6R7R8R9CcA1S11.-e$FdO5lG1Fty2ENGQ_1RcRdReSc$dSqfBbUyD8OHR5R14R7R8R15TR9CcA1S11.-17$Fk9A3Yxg4JC8a70_1RcR18R5R14R7R8R9CcA1S-1d.7.9$booleanopBooleanRcS5$MERGE",id);
                    annotation { "Feature Name" : "Sketch 10" }
                    var sketch = newSketch(context, id + "FrjLC5WzPQBzgyl_1", { "sketchPlane" : qUnion([ciLhLHGTYRDaky_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                    skCircle(sketch, "VSN5klIweAEY", { "construction" : false, "index" : "1" });
                    {
                        var CapgwEJeaLwHFr_query;
                        CapgwEJeaLwHFr_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "VSN5klIweAEY.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "VSN5klIweAEY.center", "externalSecond" : qUnion([CapgwEJeaLwHFr_query]) });
                    }
                    {
                        skConstraint(sketch, "nPHFGQU2RabL", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "VSN5klIweAEY", "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "labelRatio" : 9.195965859040546, "labelAngle" : -0.05896593046978438 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFrjLC5WzPQBzgyl_1);
                    skSolve(sketch);
                }
            };
        try(features.FrjLC5WzPQBzgyl_1(id));
        features.FZMpFDIRfyChVVw_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var rvHyZMrAxYPXWu_query;
                    rvHyZMrAxYPXWu_query = qSketchRegion(id + "FrjLC5WzPQBzgyl_1", true);
                    var btyCIAQnPNUoeX_query;
                    btyCIAQnPNUoeX_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 10" }
                    extrude(context, id + "FZMpFDIRfyChVVw_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([rvHyZMrAxYPXWu_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([btyCIAQnPNUoeX_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FZMpFDIRfyChVVw_1(id));
        return context;
        features.FzTvF3wlyQzeMWn_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFzTvF3wlyQzeMWn_1 = { "lIkUtnpswOvd.bottom" : [-0.0036299505783254377, 0.0017500000000000003, 1.0, 0.0, 3.7995057832543744E-4, 9.799505783254364E-4], "lIkUtnpswOvd.top" : [-0.005226773170201832, -0.0017500000000000003, 1.0, 0.0, 0.001976773170201832, 0.002576773170201831], "lIkUtnpswOvd.left" : [-0.0032500000000000003, -7.349458108656109E-4, -1.83697019872103E-16, -1.0, -0.0024849458108656113, 0.0010150541891343894], "lIkUtnpswOvd.right" : [-0.0026500000000000013, -7.500000000000002E-4, -1.83697019872103E-16, -1.0, -0.0025000000000000005, 0.001], "uFlIV89mOpEM" : [-7.765704649500549E-4, 0.0, 1.0, 0.0, -0.0018734295350499456, 7.765704649500549E-4], "AvbfCxQ27HvJ.bottom" : [0.0022225067774755795, 0.0017500000000000003, -1.0, 1.2246467991473532E-16, -0.0010274932225244203, -4.274932225244209E-4], "AvbfCxQ27HvJ.top" : [0.001720732995773655, -0.0017500000000000003, -1.0, 1.2246467991473532E-16, -0.001529267004226345, -9.292670042263455E-4], "AvbfCxQ27HvJ.left" : [0.00325, -8.148927525617185E-4, -1.83697019872103E-16, -1.0, -0.0025648927525617187, 9.351072474382818E-4], "AvbfCxQ27HvJ.right" : [0.002650000000000001, -1.9120157649740624E-4, -1.83697019872103E-16, -1.0, -0.001941201576497407, 0.0015587984235025944], "2qcyXZlhSo3k" : [3.8660570018722324E-4, 0.0, 1.0, 0.0, -3.8660570018722324E-4, 0.002263394299812777] };
                    {
                    }
                    var SswixBhXDrrJcI_query;
                    SswixBhXDrrJcI_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F09Jd1OdhnVJaiu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$UgM6uYNg0wyfR4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$F9HjijNrDTy9P8o_1opExtrudeRbS8$CAP_FACE",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FzTvF3wlyQzeMWn_1", { "sketchPlane" : qUnion([SswixBhXDrrJcI_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "lIkUtnpswOvd.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "lIkUtnpswOvd.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "lIkUtnpswOvd.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "lIkUtnpswOvd.right", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "uFlIV89mOpEM", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "AvbfCxQ27HvJ.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "AvbfCxQ27HvJ.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "AvbfCxQ27HvJ.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "AvbfCxQ27HvJ.right", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "2qcyXZlhSo3k", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.top", "localSecond" : "lIkUtnpswOvd.left" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.bottom", "localSecond" : "lIkUtnpswOvd.top" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.left", "localSecond" : "lIkUtnpswOvd.right" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.top" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.bottom.start", "localSecond" : "lIkUtnpswOvd.left.start" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.bottom.end", "localSecond" : "lIkUtnpswOvd.right.start" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.top.start", "localSecond" : "lIkUtnpswOvd.left.end" });
                    }
                    {
                        skConstraint(sketch, "lIkUtnpswOvd.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.top.end", "localSecond" : "lIkUtnpswOvd.right.end" });
                    }
                    {
                        skConstraint(sketch, "uFlIV89mOpEM.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "uFlIV89mOpEM.start", "localEntity2" : "lIkUtnpswOvd.right" });
                    }
                    {
                        var XIwjOLJJmqUmHP_query;
                        XIwjOLJJmqUmHP_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "uFlIV89mOpEM.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "uFlIV89mOpEM.end", "externalSecond" : qUnion([XIwjOLJJmqUmHP_query]) });
                    }
                    {
                        skConstraint(sketch, "Wwo8UzveMDGn", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "uFlIV89mOpEM" });
                    }
                    {
                        skConstraint(sketch, "zFuyqlVAKwWW", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.6 * millimeter), 'expression' : "0.6 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4186732267984055, "labelDistance" : 7.607575971633195E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "rAKuXKI2pA1P", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4498435227196667, "labelDistance" : -0.0013632196892052891 * meter });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.top", "localSecond" : "AvbfCxQ27HvJ.left" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.bottom", "localSecond" : "AvbfCxQ27HvJ.top" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.left", "localSecond" : "AvbfCxQ27HvJ.right" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.top" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.bottom.start", "localSecond" : "AvbfCxQ27HvJ.left.start" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.bottom.end", "localSecond" : "AvbfCxQ27HvJ.right.start" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.top.start", "localSecond" : "AvbfCxQ27HvJ.left.end" });
                    }
                    {
                        skConstraint(sketch, "AvbfCxQ27HvJ.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.top.end", "localSecond" : "AvbfCxQ27HvJ.right.end" });
                    }
                    {
                        skConstraint(sketch, "Wo1rvpwXCx7z", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.top", "localSecond" : "lIkUtnpswOvd.top" });
                    }
                    {
                        skConstraint(sketch, "Rw9XUu5eEr9O", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.right", "localSecond" : "AvbfCxQ27HvJ.right" });
                    }
                    {
                        skConstraint(sketch, "ord8dYA3JaOe", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.bottom" });
                    }
                    {
                        skConstraint(sketch, "DsotTujFhRjp", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "AvbfCxQ27HvJ.bottom" });
                    }
                    {
                        skConstraint(sketch, "8GcTzi83Eo3k", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.bottom", "localSecond" : "AvbfCxQ27HvJ.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "2qcyXZlhSo3k.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2qcyXZlhSo3k.start", "localSecond" : "uFlIV89mOpEM.end" });
                    }
                    {
                        skConstraint(sketch, "2qcyXZlhSo3k.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "2qcyXZlhSo3k.end", "localEntity2" : "AvbfCxQ27HvJ.right" });
                    }
                    {
                        skConstraint(sketch, "XD1tnDb67Nv2", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "2qcyXZlhSo3k", "localSecond" : "uFlIV89mOpEM" });
                    }
                    {
                        skConstraint(sketch, "9xNgIhJGHKlF", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "lIkUtnpswOvd.left", "localSecond" : "AvbfCxQ27HvJ.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.8877574308826803, "labelDistance" : -0.006186455870614704 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFzTvF3wlyQzeMWn_1);
                    skSolve(sketch);
                }
            };
        try(features.FzTvF3wlyQzeMWn_1(id));
        features.FWXBHAQmGgB1Xb4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var oaTnSTBWGegeny_query;
                    oaTnSTBWGegeny_query = qSketchRegion(id + "FzTvF3wlyQzeMWn_1", true);
                    var leuBijqqAKNvUM_query;
                    leuBijqqAKNvUM_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 5" }
                    extrude(context, id + "FWXBHAQmGgB1Xb4_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([oaTnSTBWGegeny_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "startOffsetOppositeDirection" : true, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([leuBijqqAKNvUM_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FWXBHAQmGgB1Xb4_1(id));
        features.FQWm5QdPtNFHpnG_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ZtdJwFLSSgYyWk_query;
                    ZtdJwFLSSgYyWk_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$lIkUtnpswOvdrightR4R5R6R7S7$isStartTR8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbS8$CAP_EDGE",id);
                    var wWJfaYaokfplKI_query;
                    wWJfaYaokfplKI_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$AvbfCxQ27HvJrightR4R5R6R7S7$isStartTR8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "FQWm5QdPtNFHpnG_1", { "entities" : qUnion([ZtdJwFLSSgYyWk_query, wWJfaYaokfplKI_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.OFFSET_ANGLE, "width" : { 'value' : try(0.8 * millimeter), 'expression' : "0.8 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(65 * degree), 'expression' : "65 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FQWm5QdPtNFHpnG_1(id));
        features.FrdzLAvYp5Oqv9A_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var oAwzXRoWWnSwEO_query;
                    oAwzXRoWWnSwEO_query=qCompressed(1.0,"&24d$eJxlUVtzojAU/jNnH3UaLqKPEIKyVpSEWeu+MEBSm60QFpBWf30DzOy03YdkcnLy3U5+eDbEV9HcdjbLgYtG9oIHjSpdAz/sbPow7AwZwGWblbk8X7NOqsrPusxFO+P/TnKrBUMm7Gm4DiP3MfXJgUQ+ifCJrUA18iyr7NK6aCTOQFSd7G4DysuA/CuYBcRfE+3pRbadaqbLJWBK3CTcR7qhatGMkiH3DAi5ixhC8wUEjw1bLM3txmCyUHWK3mQj9rVW/zsEHYk4sC1J8CYlURImJyagfRVd8TIZCDkr5hb8FoXPZfgn+7VtL+K5ozZ2tK/AxYQ6dElXuJg0VxA0ZYzZ8ZXF5b1f9ClSNXnvmisXtNAh2ZEcknQE2hRZn9Az5MwdTZArdRFZpWpvOmiYBXh/OI2/gIZZU4Oa1JoGp2kWXz3MBAT3pA/Mt8stvovdsUoRLSinQmcxwe3zZ/weG86m/9mp+ruNgQAtITg+eRs3LtdnDz3l1siAnG9iM8PSj3O9CtA2VxBGCaGM4OQDDJS5JA==",id);
                    var OgQHZFtKerRRzO_query;
                    OgQHZFtKerRRzO_query=qCompressed(1.0,"&250$eJxlUVtzojAU/jNnH3Ua5KKPEIKyVpSEWeu+MFxSm60QFiKt/voGmNlpuw/J5OTku5388CyIr7y97SyWQ8lb0fMyaGXlGvhhZ9GHYWfIgFJ0WZWL8zVTQtZ+pjIX7Yz/O8mt4QwtYE/DdRi5j6lPDiTySYRPbAWyFWdRZ5fORSNxBrxWQt0GlJcB+VcwE4i/JtrTi+iUbKfLJWBK3CTcR7ohG96OkmHpGRCWLmIIzW0IHltmLxfbjcFEIZsUvYmW7xut/ncIOhKVwLYkwZuUREmYnBiH7pWr4mUyEJasmJvwmxd+KcI/2a9td+HPilrY0b4CFxPq0CVd4WLSXEHQVjFmx1cWV/fe7lMkG/Ku2mvJaaFDsiM5JOkItCgyP6FnyJk7miCX8sKzWjbedNAwE/D+cBp/AQ2zpgZdUHManKaxv3qYcQjuSR8s3i63+M53xzpFtKAl5TqLDW6fP+P32HA2/c9cKiWr704GDrSE4Pjkbdy4Wp899JSbIwlyvunNDFM/zvUqQDtdQRglhDKCkw9jNrpp",id);
                    var tvRUbGTqbXMkjR_query;
                    tvRUbGTqbXMkjR_query=qCompressed(1.0,"&24e$eJxlkVuzmjAUhf/M7qPOCRfRRy5BGY8gCa3HvjBAMpoqhELU6q9vgJlOe/qQTJKdtda3ky+eDemNd8+dTUtgvBN3zsJO1q7hv+1s8jbMFBnARF/UpTjdCiVkExSqcNHO+L+SPVtOkQkJidZR7L7nAd7jOMCxf6QrkJ04iaa49i4ajQvgjRLqOai8AvCfDbUAB2usmc6iV7KbDpfgE+xmURLrgmx5N0ZGzDMgYi6iCM0XEL53dLE0txuDikq2OXqIjietTv85NDoaMaBbnPmbHMdZlB0ph/7CVXWeACJGq7kN33kVMBH9KL5te819VsT2HQ0Wuj4mDlmSlV9NoSsIuzr16eFC0/p1X9xzJFv8S3U3xkmlu6QHvM/yUWgTZP2lniFn7miDUsorLxrZetNCyyzwk/1x/AY0PDYxiEms6eW0zeJfhhmH8JXdQ/NxfaYvvjs0OSIVYYTrZky4Rpevqmn7R3JnSrafMQYDtITw8OFt3LRenzz0UVqjA3I+hc0MS18u9ahAY64gijNMKPaz30ZmunY=",id);
                    var qlfJvlFefkQkfY_query;
                    qlfJvlFefkQkfY_query=qCompressed(1.0,"&251$eJxlkVuzmjAUhf/M7qPOCXLRRy5BGY8gCa3HvjBAMpoqhELU6q9vgJlOe/qQTJKdtda3ky+eBemNd8+dRUtgvBN3zsJO1q7hv+0s8jbMFBnARF/UpTjdCiVkExSqcNHO+L+SPVtO0QISEq2j2H3PA7zHcYBj/0hXIDtxEk1x7V00GhfAGyXUc1B5BeA/G2oCDtZYM51Fr2Q3HS7BJ9jNoiTWBdnyboyMmGdAxFxEEZrbEL531F4uthuDikq2OXqIjietTv85NDoaMaBbnPmbHMdZlB0ph/7CVXWeACJGq7kF33kVMBH9KL5te819VsTyHQ0Wuj4mDlmSlV9NoSsIuzr16eFC0/p1t+85ki3+pbob46TSXdID3mf5KLQIMv9Sz5Azd7RBKeWVF41svWmhZSb4yf44fgMaHpsYZEHM6eW0jf0vw4xD+Mru4eJxfaYvvjs0OSIVYYTrZmy4Rpevqmn7R3JnpVRK1p9JBg+0hPDw4W3ctF6fPPRRmqMJcj7lzQxTXy71qECTriCKM0wo9rPfoP67uw==",id);
                    var iNkPAtEcftDxmK_query;
                    iNkPAtEcftDxmK_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$lIkUtnpswOvdtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var DirvZjyCVJZLwm_query;
                    DirvZjyCVJZLwm_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$lIkUtnpswOvdbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var GKuzBZHBvkxVvV_query;
                    GKuzBZHBvkxVvV_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$AvbfCxQ27HvJtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var IgFwcRBuAnvIrg_query;
                    IgFwcRBuAnvIrg_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$AvbfCxQ27HvJbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "FrdzLAvYp5Oqv9A_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([oAwzXRoWWnSwEO_query, OgQHZFtKerRRzO_query, tvRUbGTqbXMkjR_query, qlfJvlFefkQkfY_query, iNkPAtEcftDxmK_query, DirvZjyCVJZLwm_query, GKuzBZHBvkxVvV_query, IgFwcRBuAnvIrg_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FrdzLAvYp5Oqv9A_1(id));
        features.FOB3XOsx4weMETp_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFOB3XOsx4weMETp_1 = { "mmwlKCVUjFH3.bottom" : [0.0, 0.0015000000000000002, -1.0, -1.2246467991473532E-16, -0.008513813838362694, 0.008513813838362694], "mmwlKCVUjFH3.top" : [8.497434399678026E-34, 0.001699999999999999, -1.0, -1.2246467991473532E-16, -0.008513813838362694, 0.008513813838362694], "mmwlKCVUjFH3.left" : [0.008513813838362694, 0.0017084225416183485, -1.8369701987210297E-16, 1.0, -2.0842254161834717E-4, -8.422541618348378E-6], "mmwlKCVUjFH3.right" : [-0.008513813838362694, 0.0017084225416183461, -1.8369701987210297E-16, 1.0, -2.0842254161834717E-4, -8.422541618348161E-6], "mmwlKCVUjFH3.middle" : [0.0, 0.0015999999999999999], "GDZp98Ui8FnP.bottom" : [8.459500968456266E-4, -0.001699999999999999, -1.0, 0.0, -0.007667863741517067, 0.00935976393520832], "GDZp98Ui8FnP.top" : [0.0, -0.0015000000000000002, -1.0, -1.2246467991473532E-16, -0.008513813838362694, 0.008513813838362694], "GDZp98Ui8FnP.left" : [0.008513813838362694, -0.001344455616362396, 1.8369701987210297E-16, 1.0, -3.55544383637603E-4, -1.555443836376044E-4], "GDZp98Ui8FnP.right" : [-0.008513813838362694, -0.0013444556163623893, 1.8369701987210297E-16, 1.0, -3.555443836376097E-4, -1.5554438363761113E-4], "GDZp98Ui8FnP.middle" : [0.0, -0.0015999999999999996] };
                    {
                    }
                    var FsvhNeXByuvdlN_query;
                    FsvhNeXByuvdlN_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F09Jd1OdhnVJaiu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$UgM6uYNg0wyfR4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$F9HjijNrDTy9P8o_1opExtrudeRbS8$CAP_FACE",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FOB3XOsx4weMETp_1", { "sketchPlane" : qUnion([FsvhNeXByuvdlN_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "mmwlKCVUjFH3.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "mmwlKCVUjFH3.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "mmwlKCVUjFH3.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "mmwlKCVUjFH3.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "mmwlKCVUjFH3.middle", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "GDZp98Ui8FnP.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "GDZp98Ui8FnP.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "GDZp98Ui8FnP.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "GDZp98Ui8FnP.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "GDZp98Ui8FnP.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "mmwlKCVUjFH3.middle", "localEntity1" : "mmwlKCVUjFH3.top.start", "localEntity2" : "mmwlKCVUjFH3.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "mmwlKCVUjFH3.middle", "localEntity1" : "mmwlKCVUjFH3.top.end", "localEntity2" : "mmwlKCVUjFH3.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.top", "localSecond" : "mmwlKCVUjFH3.left" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.bottom", "localSecond" : "mmwlKCVUjFH3.top" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.left", "localSecond" : "mmwlKCVUjFH3.right" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.top" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.bottom.start", "localSecond" : "mmwlKCVUjFH3.left.start" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.bottom.end", "localSecond" : "mmwlKCVUjFH3.right.start" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.top.start", "localSecond" : "mmwlKCVUjFH3.left.end" });
                    }
                    {
                        skConstraint(sketch, "mmwlKCVUjFH3.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.top.end", "localSecond" : "mmwlKCVUjFH3.right.end" });
                    }
                    {
                        var EqUrbYAVxoswXs_query;
                        EqUrbYAVxoswXs_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "mmwlKCVUjFH3.middle.positionSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.middle", "externalSecond" : qUnion([EqUrbYAVxoswXs_query]) });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "GDZp98Ui8FnP.middle", "localEntity1" : "GDZp98Ui8FnP.top.start", "localEntity2" : "GDZp98Ui8FnP.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "GDZp98Ui8FnP.middle", "localEntity1" : "GDZp98Ui8FnP.top.end", "localEntity2" : "GDZp98Ui8FnP.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.top", "localSecond" : "GDZp98Ui8FnP.left" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.bottom", "localSecond" : "GDZp98Ui8FnP.top" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.left", "localSecond" : "GDZp98Ui8FnP.right" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.top" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.bottom.start", "localSecond" : "GDZp98Ui8FnP.left.start" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.bottom.end", "localSecond" : "GDZp98Ui8FnP.right.start" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.top.start", "localSecond" : "GDZp98Ui8FnP.left.end" });
                    }
                    {
                        skConstraint(sketch, "GDZp98Ui8FnP.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.top.end", "localSecond" : "GDZp98Ui8FnP.right.end" });
                    }
                    {
                        var PeyLzTcsZwZfXT_query;
                        PeyLzTcsZwZfXT_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "GDZp98Ui8FnP.middle.positionSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.middle", "externalSecond" : qUnion([PeyLzTcsZwZfXT_query]) });
                    }
                    {
                        skConstraint(sketch, "t6qQoX9vgCvJ", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "GDZp98Ui8FnP.left", "localSecond" : "mmwlKCVUjFH3.left" });
                    }
                    {
                        skConstraint(sketch, "NGusvvQ597hI", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.bottom", "localSecond" : "GDZp98Ui8FnP.top" });
                    }
                    {
                        var lrQNnEgFWkMoub_query;
                        lrQNnEgFWkMoub_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$lIkUtnpswOvdtopR4C6S4$FACER6R7R8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbSa$SWEPT_FACE",id);
                        var iIxTKMjdPjRCvX_query;
                        iIxTKMjdPjRCvX_query=qCompressed(1.0,"&20f$eJxlkVtTwjAQhf/M+ihjKAV5bEsKGaXQTR30qZM2ETLSi2kQ8dfblg7jjI85eznfntz5LsQnZS7rKc8gO6pSKhmaqvBI8NBqZAxSN6LI9P4krK7KhbDCI+vx/0pyqRUnDmyQLVnkPacLuqXRgkbBG59DZfRel+LY9ItdLkCVVttLN+ULoLcHnwBdLGlLc9CNrcxVfIQAqZewTdQWqlqZ3pJJfwxMeoQTMppC+JN8hc75eIl/1HpXpuSsjdrUrftnd2K/SAJ/okmwSmmUsOSNK2g+lM0PVwAmeT5y4cg+XmxZN+fNl2y5DxZdnOIMH/kMdMOtMDbBeZBfjecQ7l79lRcXy71PXrNJSqqafltzkgrzDt3bpsNNQ8KstNU1CCRdmjhGByeDMnjhHDPMUaLi98QZOWCrGt1g1gYUegEdWsi0tRDAd3SbpL1+G//DF+8KN5ZbG4Wrulx2fMFBFO/K9MP+c/tPPeEvhnmqDg==",id);
                        skConstraint(sketch, "0HNyVVuQobbf", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(lrQNnEgFWkMoub_query, iIxTKMjdPjRCvX_query)]), "localSecond" : "GDZp98Ui8FnP.top" });
                    }
                    {
                        var vsICjvluyRwsDV_query;
                        vsICjvluyRwsDV_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$lIkUtnpswOvdbottomR4C6S4$FACER6R7R8CbA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRbSa$SWEPT_FACE",id);
                        var cidPcpUdiJcees_query;
                        cidPcpUdiJcees_query=qCompressed(1.0,"&212$eJxlkV9zojAUxb/M7eN2GhWtj4BBM1tRbtixfWICyWqmQtgQ69pP34BMZ2f2Mef+Ob978hAFkF2UvW3nvITyrBqpZGJNHZL4yWtkAlJ3oi718SKcNs1KOBGS7eT/Sn5rFSdT2CFbszR8KVZ0T9MVTeM3vgRj9VE34twNiwMuQDVOu1s/FQmg3w8+A7paU09z0p0z9i4+Q4w0zNku9QXTKjtYMhlNgMmQcEIe55B85h/J9Hq+ZZ9qe2gKctVW7Vrv/qc/cVgkgf+kebwpaJqz/I0r6N6Vq053ACZ59RjAmb3/ck3bXXcf0nOfHAY4xwU+8wXojjthXY7LuLobLyE5vEabMKvXx4i8lrOCmJb+dfYiFVY9ergvxpvGhFnjzD0IJH2aOMEpzkZl9MIlllihRMV/kKk/rzTOmRqDeOEzSsKYjl1k7l0E8APd58Wgf2/4BzE71EEm9y5NNm2z7hHjk6h/KzsMRy/+qwbIL6xWq1M=",id);
                        skConstraint(sketch, "O0NlgS2RdnSD", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(vsICjvluyRwsDV_query, cidPcpUdiJcees_query)]), "localSecond" : "mmwlKCVUjFH3.bottom" });
                    }
                    {
                        skConstraint(sketch, "2H2LPeeOWGHa", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "mmwlKCVUjFH3.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 1.8508066106027015, "labelDistance" : 9.823786094784737E-4 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFOB3XOsx4weMETp_1);
                    skSolve(sketch);
                }
            };
        try(features.FOB3XOsx4weMETp_1(id));
        features.F089lPHFIe9NG72_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var HwfdYjgqyfYmMW_query;
                    HwfdYjgqyfYmMW_query = qSketchRegion(id + "FOB3XOsx4weMETp_1", true);
                    var jLlUPzWRgiUfSf_query;
                    jLlUPzWRgiUfSf_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FEM98VXvADy5i88_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$DUzyZOCtjnuhR4C6S4$BODYR6R7R8CbA1S11.9$FMeImIfC2cCvJdT_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 6" }
                    extrude(context, id + "F089lPHFIe9NG72_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([HwfdYjgqyfYmMW_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(6.25 * millimeter), 'expression' : "6.25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([jLlUPzWRgiUfSf_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F089lPHFIe9NG72_1(id));
        features.FrLxbMbExBfbtUp_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var haNoCHoTSGHNns_query;
                    haNoCHoTSGHNns_query=qCompressed(1.0,"&2c7$eJx9UdGSmjAU/ZnbR50NAuojYFDGFTWhde0LE0iqqUJoiFr9+gZtd9zpzD4kk+Sec+45N19CD9Ynoa8LjxbAhZZnwWOtqsCJXhYeeel2ihzgsmVVIXcnZqSqJ8ywAC2c/yvZtREUDWBJkmmSBq/5BK9wOsFptKVjUFruZM2ObYDuwgxEbaS5dqyQAX6/UBfwZIqtp71sjdKPxxFEBAdZskxtQTVC31smPHQg4QGiCPV9iF819UeD+cyhslRNji5Si2Vju//qgt6FONA5zqJZjtMsybZUQHsQptw/DCScln0PvotywmXyk32bt9b33hAvGlpjcRBhMiQjMo7KR9MxxLpaR3RzoOvqdvbPOVIN/m30iQtS2pR0g1dZfid6BLlP7B4a9odWoFDqKFitmvBxsDQXouVqa+fkE9QNmzhkQNzAvX+MR/yPHnoC4lt2jgeX43V9E4tNnSNSEk6EDePDMTl8NXXTXpZnXihjVPVRhiDxF91zUH8ARjWfAVw4ih/mM0QPufAelg5BttQwbeInx2gE8eYtnAXraroL0Vvhdpa7Xw5W/4b1nLLnMEsq7CrB4saQpBkmFEfZH62z3Zs=",id);
                    var BQoVuobTBfzUks_query;
                    BQoVuobTBfzUks_query=qCompressed(1.0,"&2c7$eJx9UV1z2jAQ/DPXR5jI+AMeZSODSzBY8pSQF49sK6AGI9cWTuDXV4Y2QyYzeZBGp7vd27374TuQnERzXjosh1I0shNl2KgKW8HD0qEP/c2QBaVseZXL3YlrqY5TrjlGS+trJj3XgqERrGg0i2L8mE3JmsRTEgdbNgHVyJ088kOL0ZWYgzhqqc89yudAPgJmA5nOiNG0l61Wze1zDAElOI1WsUmoWjTXllHpWxCVGDGEhi6Ejw1zx6PF3GKyUHWG3mQjVrXp/qc3eiUqgS1IGswzEqdRumUC2lehi/1NQFSyYmjDsyimpYx+81+L9iBeNHUCz+gKcUCoR8d0EhS3nhMImyoJ2OaVJdWlc7sMqZq86+ZUCloYk2xD1ml2BToU2XfoAfKGniHIlToIflS1f3sYmA3Bar01Y3Ip6mdNLTqiNrave3Go+1nDQEB4Sbtw9HY4Jxex3BwzRAtaUmG8uIC7/CV4Tyxv3v3Mldaq+kxDkfhXPbDQcARa1d8VDJBR903eAbPovf5wyzyQLdO80eGdZDSGcPPkz3FSzXY+esrtXnO/Zbz+P617mwOLG1BuTgGmbgJRnBLKSJD+Baq13L0=",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "FrLxbMbExBfbtUp_1", { "entities" : qUnion([haNoCHoTSGHNns_query, BQoVuobTBfzUks_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FrLxbMbExBfbtUp_1(id));
        features.FVy7SUdzLp9pVMw_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var GjZQQyeppHnBcU_query;
                    GjZQQyeppHnBcU_query=qCompressed(1.0,"&267$eJyFUNtumzAYfhnvMqjmEOCSgyHWFkhsV0l3gwBbiVWCGThJ06evE7pq2i52Z/+fvuO32APbsxhva482gItRXgTPRnWKnOTJ3KANuJzqUyMP51pL1ae1riO4tv9F2G0QFDqgJDjHRfSjStEGFSkqkhcaAjXKg+zrborgQ7gGotdS3+6suAbo60NdgNIcmTRHOWk1zscAJARFDJeFAdQgxocl5rENMI8ghdBaguydXTLn2t2272K96yt4laMoB+P+617xIcQB/Y5YsqpQwTB7oQJMr0K3xzkA5rS1HNDh12fdD9O1vHCtBuIlvomVRQkiPglImLSzZQiy3T5eRdtTfojhvnErqAb0psczF6Q1HekObVh1J95LE3hfjtjEIe48A/HIcpYkDWkJJ4IuoGN5wKx11AaF7icMlwaH/v9kfidbCJCVsbMvpzf3KtaIDRX8NGitBXRBnv4cwuBZBlm/+cPniw8DkD0FYbdZZViERe7bDwHo/+W1sKHlmyEapTpR92qI54epHwJcMEQoStgHCD+/eg==",id);
                    var juvfFmUMxbplZN_query;
                    juvfFmUMxbplZN_query=qCompressed(1.0,"&26a$eJyFUE1zojAY/jPZo05fPkSOgEEzXUETutoTAySjbIGwEKX21zdIt9PpHvaWvM88nz98G+0vorttbZYjLrryKnjYydozgwd9AwPxss/qvDxdMlXKZpWpzIOt8S+S3FrBwEQxJWsSeT/TFd7haIWj4Jm5SHblqWyyqvfgLpwh0ahS3UaWnyH8+WEWwqs11mnOZa9kNx2XKKDYS0gcaUC2ortbEu4biHAPGMB8gcK35BqaQ3Xbv4ntoUlhKDsRt9r9z1jxLsQRe8RJsElxlJDkmQnUvwhVnKcAhLNCC1Xk5Uk1bT/EV55LpWRN7cDRyUIvwNShS+oGxeTqovBw9Dfevl6ffDjmVgqyxa+qu3BBC12THfAuSUfi2JvCOB41qEmtaQlq08UkSXNaUE4Fm4E5t5Ee7Kw0CtYHDAuNg/M/mb/JZgKFsW8e4/7VGsQWJ20KHwbFfAYWquuhegx+Pf0ON+YXn08+LFH4sHSr3SYkwo3WjnEXAOeb18yAuaOHyKWsRNbI1p8eur6LSJRgynCQvAP7KsEg",id);
                    var HzDLFbdrsVdHXr_query;
                    HzDLFbdrsVdHXr_query=qCompressed(1.0,"&267$eJyFUElzmzAU/jOvRzN5LAaOLALT1tiW6NjphWFRbU1tRAFv+fURJs1k0kNv0vvmW7/4FmzOvLsvLVZCzTtx4XXUyZNnBE/qhjrUoi9Opdifi0HIJiyGwsOl/i+S3VvO0IAVTeIk9b7nIVmTNCRp8MxckJ3Yi6Y49h4+hAvgzSCG+8jyCyDvH2YCCWOi0hxEP8huOjoQUOJlySpVgGx597BMal+HpPaQIWpziF6yS2Rcj/fNC19umxyvouOrVrn/GSs+hGpg30gWLHKSZkn2zDj0v/lQHaYASc0qzQDvUv4KbhvdXly+DrKlVmCrWJEXEGpTh7pBNVm6EG13/sLbnOK9j7vSzFG25DZ055rTSnVkW7LO8pE4lqY4Lkd1alBzmoFadD5J0pJWtKaczdDQLFBrHQaFovkG41zhaP9P5m+yGYdo5Ru7VX8zr3xJsjbHN4NKm6EJcfizdZ0fwoma9Qefdz46ED057nG9iBLuprGtPwTQ/uQ101Gz1RCllEdeNLL1p4eq70KSZoQyEmSv6gW+nA==",id);
                    var zyBWGlXBRucyfV_query;
                    zyBWGlXBRucyfV_query=qCompressed(1.0,"&26a$eJyFUMtymzAU/Rl1aU8uD2OWIAtDU4MtqbWzYnioNi0gCvIrXx9h0kynXXQn3TPn+cm30e4s+vvGZjkqRV9dRBn0svFM/KRvYKCyGrImr47nTFWyXWUq82Bj/IvweycYmCih0TqKvS/pimxJvCIxfmEukn11rNqsHjx4CGdItKpS95HlZ4h8fJiFyGpNdJpTNSjZT8clwpR4PEpiDchO9A/LqPQNFJUeMID5AgWv/BKY1/q+exWbfZvCtepF0mn3X2PFh1CJ2DPhOExJzCP+wgQafgpVnKYAUckKLeRd8u/4tjOc8PI5l0rJhtrY0ckCDxPq0CV1cTG5uijYH/zQ2zXrow+H3EpBduSm+nMpaKFrsj3Z8nQkjr0pjONRg5rUmpagNl1MkjSnBS2pYDMw5zbSg52URsF6h2GhcXD+J/M72UygIPHNQzLcrKvYEN6l8G5QzGdgoaa51s/429cfQWj+4fPBhyUKnpZuvQ2DSLjx2jEeAuD85TUzYO7oIXIpa5G1svOnh67voijmhDKC+RvaZcBC",id);
                    var ISvOfXcDSKnXWx_query;
                    ISvOfXcDSKnXWx_query=qCompressed(1.0,"&222$eJxlUNuSmjAYfpn0ch0DuMAlhKDRCvZPuu1eMZGkaywSCljXt2+Qmc50e/cf5jt+Slfoy1X39/2KH5HSvfmtVd7bS+KRpbthDykzyMvRvF3laGybyVEmeO/9/xH3TnPsoxLYmhXJ5yqjB1pktCCvPEa2N2+mlc2Q4AexRLodzXifUKlE9O/CA0SzNXVuTmYYbT8fI0SAJoKVhXvYTvcPSaZSDzGVYI7x4hnly3ircKlO7ctWmmuFb6bXZefUf00RH0QK8R0VZFPRQjDxyjUafuqxPs0GmOL1IkCSEbaDNNwSgEb/GGFFQucrTwiFECKIST1rxiiPN2dzLvpM3ONDZCtsO/o+9leloXYh+Td6ENUEnFIDnqoDD3wI5h5gBc//Uj5plJep/70c3oOb3lPRVRhqUKCdNR9dLrdmR16+nvONP9rO4XHwgQBHrokobg6bnOm4WIfegwGHH8SevOUidBGO1jZatrZL58EZjxErBAVOifgDBwysJw==",id);
                    var dLFEpBkajodedz_query;
                    dLFEpBkajodedz_query=qCompressed(1.0,"&225$eJxlkF2TmjAUhv9MermOQRS4hBA0WsGepLvdKwZJusYKoRDr+u8bZKYz3b1LzpnzvB9fkiX6dlX9fb/kRyRVr/8omfWmiT0ydzPsIamHqjnqt2tltWnTylYx3nufN+LeKY4XqAC2Znn8tUzpgeYpzckrj5Dp9Ztuq8sQ4we4Qqq12t7Hq6RC9N+H+4ima+rcnPRgTT8NQ0SAxoIVuVuYTvUPSSYTDzEZY47xbIWyebSVuJCn9nlb6WuJb7pXRefUf48RHyCJ+I4KsilpLph45QoNv5StT5MBJnk981HFCNtBEmwJwEX9tLAkgfOVxYRCACFEpJ40I5RFm7M+530q7tEhNCU2HX23/VUqqF1I/kIPohwPx9SAx+rAgwX4Uw+whNX/yCeFsiJZ/CiGd/+m9lR0JYYaJChnbYWa5nbZkefv52yzOBprTeMQ2P/AwKErI4wuh03GVJSvA+8BwcEHvSdvPgtciqMxF1W1pkumh/MeIZYLCpwS8Rc3Gq1s",id);
                    var pHkFYXZzKETDRA_query;
                    pHkFYXZzKETDRA_query=qCompressed(1.0,"&222$eJxlUMtymzAU/Rl1GY+FcUBLEMKWUwO9UtOmG0ZGaqzEQRRwE/99hZnpTJLdfcx5fknX6NvZ9Jf9WhyQNr39a3Teu5ckoEt/wwHSdlAvB/t4VqN1baZGleB98PkjL50ReIVK4BteJF/rjFWsyFhBHwRBrrePtlWnIcFXYoVMO9rxMqFShdj/RYSIZRvm3RztMLp+PsaIAkskLwv/cJ3pr5JcpwHiOsEC48Utypdkp3Gpj+39TtlzjV9tb8rOq/+ZIl6JNBJ3TNJtzQrJ5YMwaHg2Y3OcDXAtmkWIFKf8DtJoRwFO5vcIaxp5X3lCGUQQA6HNrElQTrZP9qnoM3khVexq7Dr2NvZnbaDxIcUPVsl6Ak6pAU/VQQArCOceYA237ylvDMrLdPWzHN7CV7NnsqsxNKDBeGsrtMl+dST+buO8rUbXeTwOPxDg2DcRk1O1zbkhxSYKrgw4+iB2EywXkY9wcO5kVOu6dB68cYJ4IRkIRuU/21Grxg==",id);
                    var bpiSGJkOTajqXc_query;
                    bpiSGJkOTajqXc_query=qCompressed(1.0,"&225$eJxlkNtymzAQhl9GvYzHwtigSxDCllMDXdRDesPISI2V2oiC3MRvX2FmOtP0Ttqd/f7Dh3SNPl31cDus6yNSejC/tcoHe0kCuvQzHCBlRnk5muerdMZ2mXQywYfg/4249brGK1QC3/Ii+dhkrGJFxgr6VBNkB/NsOnkeE3wHS6Q7Z9xtukolYn8/dYhYtmXezcmMzg7zMEYUWCJ4WfiF7fVwl+QqDRBXCa4xXmxQviR7hUt16r7spbk2+NUMuuy9+q8p4h2kUP3IBN01rBBcPNUajT+1a0+zAa7qdhEiySl/hDTaU4Cz/uFgTSPvK08ogwhiILSdNQnKye7FvBRDJm6kim2Dbc/e3HBVGlofsv7KKtFMh1NqwFN1EMAKwrkHWMPmX+SDRnmZrr6V41v4qg9M9A2GFhRob22Dttn3nsSfTZx31dE6Zy8egcN3DBz7MmJyrnY516TYRsEdgqN3eg/BchH5FEdrz1p2tk/nh/dOEC8Eg5pR8QcKS60L",id);
                    var LrFTXYvFrEGzjx_query;
                    LrFTXYvFrEGzjx_query=qCompressed(1.0,"&250$eJxlUUtzmzAQ/jPboz0W5nnkIWzGMWCJNnUuDCA1UWMQFdiJ8+srYKbTpgdptFp9r9WXwILTlav70aI1MK7EjbNYydY3ws3RIptpp8gAJoaqrcXztRqF7KJqrHx0NP7vFPeeU7SFjCS7JPUfygjnOI1wGp6pB1KJZ9FVl8FHM3EFvBvFeJ9QQQX4T0FNwNEOa08vYhilWi5dCAn2iyRLdUP2XM2SCQsMSJiPKEJrG+IHRW13e9gbVDSyL9GbUDzrtfqvKehMxIAecBHuS5wWSXGmHIZXPjYvi4GE0WZtwhNvIiaSn9W3w3DhP0ZihY72FfshJg5xiRc2i6YHsWpPIX18paf242bfSiR7/D6qK+Ok0SHpI86LcgZaBJl/oVfIWTuaoJbywqtO9sFy0DATwiw/z7+AplkTg2yJuQxO09j/elhxiLNg+z0b3s03fsSFDk4awgjXWWzYRU+9534VbtzltRxH2X52MnEgF+KN613yfZxwL905xkyCnE96K8PUj2u9GtBOPUjSAhOKw+I34c65Fw==",id);
                    var KwjpzDivFiWBCf_query;
                    KwjpzDivFiWBCf_query=qCompressed(1.0,"&24d$eJxlUUtzmzAQ/jPboz0WD2OOIITNOAZbokndC4ORmigBiwpsx/31FTDTSdKDNFqtvtfqW+jC4SL0feeyE3Ch5VXwWKsmsPBi59LFsDNkAZdd2Zzk86XspTpHZV8GaGf938nvrWDIhowm6yQNHoqI7EkakRQfmQ9Ky2d5LusuQCNxCeLcy/4+oMISyL+COUCiNTGeXmTXKz1drgBTEuRJlpqGaoUeJRMeWpDwADGE5kuIHzRbruztxmKyUm2BblKLrDXqv4egIxEHtiU53hQkzZP8yAR0b6KvXiYDCWfV3IGfooq4TF7Lx21Xi189dbFnfMUBJtSjK+rjatL0IdbNAbOnN3Zo/lyX1wKplrz3+sIFrUxI9kT2eTECXYqcD+gZ8uaeITgpVYvyrNpwOhiYAzjbH8dfQMOsqUVt6kyDMzTLzx5mAuIstH9k3btzEzuSm+C0opwKk8WGprnVW/z4/TXe2L1qv9oYCNAK4sXKr/ebOBF+uvaskQF5X8RmlmMen8yqwNj0IUlzQhnB+V+03bgz",id);
                    var rBLerQpPVLDgLO_query;
                    rBLerQpPVLDgLO_query=qCompressed(1.0,"&24e$eJxlUVuTmjAU/jOnjzqGi8AjhKCMK2hCd2tfGCSZNbtiaEBd99c3wEyn3T4kk5OT73byLXJhfxX6sXXZEbjQ8iZ4olUTWnixdeli2BmygMuuao7y9Vr1Ul3iqq9CtLX+7xSPVjBkQ07TVZqFT2VMdiSLSYYPLACl5au8VOcuRCNxBeLSy/4xoKIKyJ+COUDiFTGeTrLrlZ4ufcCUhEWaZ6ahWqFHyZRHFqQ8RAyh+RKSJ82Wvr1ZW0zWqi3RXWqRt0b91xB0JOLANqTA65JkRVocmIDuXfT1aTKQclbPXfgp6pjL9K163nTG96mnLvaMsSTEhHrUpwGuJ9EAEt3sMXt5Z/vm87a8lUi15KPXVy5obVKyF7IryhHoUuT8hZ4hb+4ZgqNSZ1FdVBtNBwNzAOe7w/gNaBg2tahNnWlyhmb5r4eZgCSP7B959+HcxZYUJjmtKafChLGhae7nDX7+/pas7V61X20MBMiHZOEH5906SUWQrTxrZEDeF7GZ5ZjHR7NqMDYDSLOCUEZw8RudO7in",id);
                    var ALhSXdDbeifIPx_query;
                    ALhSXdDbeifIPx_query=qCompressed(1.0,"&251$eJxlUUuPmzAQ/jPTY6KY8DyCMQnKBohNu81eEA9r427A1JDspr++BqSq3R5seTz+XuMvgQWnG1ePo8UqaLgSd95ESra+gTdHi26mnSEDGjGUbSVeb+UoZBeWY+mjo/F/J3/0nKEtpDTexYn/VIQkI0lIEnxmHkglXkVXXgcfzcQl8G4U42NCBSWQPwUzgYQ7oj1dxDBKtVy6gCnx8zhNdEP2XM2ScRMYEDc+YgitbYieFLPd7WFvMFHLvkDvQvG01+o/p6AzUQPsQHK8L0iSx/mZcRje+FhfFgNxw+q1BS+8DhsR/yi/HQbt+zJSCzvaWORjQh3qUg/Xi6gHkWpPmD2/sVP7627fCyR78jGqW8NprVOyZ5LlxQy0KDL/Qq+Qs3Y0QSXllZed7IPloGEm4DQ7z9+ApmFTg26puUxO09j/elhxiNJg+z0dPsx3fiS5Tk5r2lCuw9iwC196z/0q3KjLKjmOsv3sZOJALkQb17tm+yjmXrJzjJkEOZ/0VoapH1d61aCdehAnOaGM4Pw3y4i5iw==",id);
                    var vsbCycsUYkTQAL_query;
                    vsbCycsUYkTQAL_query=qCompressed(1.0,"&223$eJxlkFFzojAUhf9M9rGOASnwCCFotIK9yXa3T0wkmRpXCQWs9d83yMzObPctuXfuOd85P9IAPV90d9sGfI+U7syHVnlnz4lH5m6GPaRML89783aRg7FNJgeZ4K33/0bcWs2xj0pgS1YkT1VGd7TIaEFeeYxsZ95MI099gu/CEulmMMNtvEolon8/fIFotqSO5mD6wXbTMEIEaCJYWbiFbXV3t2Qq9RBTCeYYzx5RPo/XCpfq0LyspblU+Go6XbbO/X2MeBdSiG+oIKuKFoKJV65R/0cP9WECYIrXswBJRtgG0nBNABz3YYCAhA4sTwiFECKIST2ZxiiPV0dzLLpM3OJdZCtsW/o5dBeloXYp+S+6E9V4OMYGPHYHHviwmIqAAB7/lXzQKC9T/3fZfy6uektFW2GoQYF2bD46n6+nDXn5ecxX/mBbd48X3wRw5KqI4tNulTMdF8vQuyvg8JvZgzefhS7C3tqTlo1t0+nhwGPECkGBUyK+ANx9rJs=",id);
                    var pBBOPtdxtCksqM_query;
                    pBBOPtdxtCksqM_query=qCompressed(1.0,"&226$eJxlkF2TmjAUhv9MermOQRG4hBA0WsGepPtxxUSSWWOFUMC6/vsNMtOZbu+Sc+Y878e3xEc/rrq7731+REp35o9WWWfr2CNzN8MeUqaX9dG8X+VgbJPKQcZ47/2/EfdWc7xABbA1y+PvZUoPNE9pTt54hGxn3k0jL32MH2CJdDOY4T5eJRLRvx++RDRdU+fmZPrBdtMwRARoLFiRu4VtdfeQZCrxEFMx5hjPViibR1uFC3VqnrfSXEt8M50uWqf+e4z4ACnEd1SQTUlzwcQb16j/pYfqNBlgilczH0lG2A6SYEsAnO/TAD4JnLEsJhQCCCEi1SQaoSzanM0571Jxjw6hLbFt6cfQXZWGyqXkL/QgyvFwjA147A48WMByKgJ8WP2LfNIoK5LFa9F/LG96T0VbYqhAgXbeVqiub5cdef55zjaLox0GWzsEXn5h4NC1EUaXwyZjOsrXgfeA4OCL3pM3nwUuxdHai5aNbZPp4bxHiOWCAqdEfAIN9q3g",id);
                    var IthSLHykRnjevf_query;
                    IthSLHykRnjevf_query=qCompressed(1.0,"&223$eJxlkEFzmzAQhf+MeozHwiagIwhhy6mBrJS26YWRkSZW6iAKOIn/fYSZyUzTm7Q7+9733rc0RPdn01/2oTggbXr7anTeu5ckoEs/wwHSdlAvB/t0VqN1baZGleB98P9GXjoj8AqVwDe8SL7XGatYkbGCPgqCXG+fbKtOQ4KvwgqZdrTjZbpKFWKfH7FGLNswT3O0w+j6eRgjCiyRvCz8wnWmv1pynQaI6wQLjBe3KF+SncalPrY/dsqea/xme1N23v3vFPEqpJG4Y5Jua1ZILh+FQcMfMzbHGYBr0SxCpDjld5BGOwrguY8jhDTyYHlCGUQQA6HNbEpQTrbP9rnoM3khVexq7Dr2PvZnbaDxKcVPVsl6OpxiA566gwBWsJ6LgBBu/5W8MSgv09Wvcnhfv5k9k12NoQENxrOt0Cb73ZH4wcZ5W42u8/d4/UUAx76KmJyqbc4NKTZRcFXA0Rezm2C5iHyEg3Mno1rXpfPDgxPEC8lAMCo/ALDRrDo=",id);
                    var habCQIhhanhEoz_query;
                    habCQIhhanhEoz_query=qCompressed(1.0,"&226$eJxlkNtymzAQhl9GvYzHwsagSxDCllMDXdFDesPISBMrtREFuYnfPsLMdKbpnbQ7+/2HT2mIvlz1cDuE4oiUHswfrfLBXpKALv0MB0iZUV6O5vkqnbFdJp1M8CH4f1Pfei3wCpXAt7xIPjcZq1iRsYI+CYLsYJ5NJ89jgu9giXTnjLtNV6lE7O9HrBHLtsy7OZnR2WEexogCS2peFn5hez3cJblKA8RVggXGiw3Kl2SvcKlO3be9NNcGv5pBl71X/z1FvIMUEo+spruGFTWvn4RG4y/t2tNsgCvRLkIkOeWPkEZ7CuB9nxyENPLG8oQyiCAGQttZlKCc7F7MSzFk9Y1UsW2w7dmbG65KQ+tTiu+sqpvpcIoNeOoOAljBei4CQtj8i3zQKC/T1Y9yfFu/6gOr+wZDCwq097ZB2+xnT+KvJs676midsxePwOsPDBz7NmJyrnY516TYRsEdgqMPeg/BchH5FEdrz1p2tk/nh/dOEC9qBoLR+h3hGK1/",id);
                    annotation { "Feature Name" : "Fillet 5" }
                    fillet(context, id + "FVy7SUdzLp9pVMw_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([GjZQQyeppHnBcU_query, juvfFmUMxbplZN_query, HzDLFbdrsVdHXr_query, zyBWGlXBRucyfV_query, ISvOfXcDSKnXWx_query, dLFEpBkajodedz_query, pHkFYXZzKETDRA_query, bpiSGJkOTajqXc_query, LrFTXYvFrEGzjx_query, KwjpzDivFiWBCf_query, rBLerQpPVLDgLO_query, ALhSXdDbeifIPx_query, vsbCycsUYkTQAL_query, pBBOPtdxtCksqM_query, IthSLHykRnjevf_query, habCQIhhanhEoz_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FVy7SUdzLp9pVMw_1(id));
        features.F79FLS9aXsHxPWZ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wFsxNdcNMhqDjk_query;
                    wFsxNdcNMhqDjk_query=qCompressed(1.0,"&2e0$eJyNUduSmjAYfpn0UscAClxyCIhdDibZqr1hkGQxWyUU8MA+/QZtO912OtO7JH++4//JnYP1mbdDbJI9YLwVF86CVp4czZvFcwI1wERXnPaiOhe9kLVf9IUDY+3vCR0aTqAOUhyFUeI85T7KUOKjxNsRG8hWVKIujp0D78QF4HUv+mFEuQVAvy7EAMgPkXJzEF0v28ejBTyMHBqliRrIhrd3yYi5GoiYAwmE0wUIZvaKwZQd6i+rQpxzeBUtTxul/n2MeCdigHxG1FvmKKER3REOum+8Lw8PAxEjJXiu4sV5l1Sz6/CC556pHAWOh7CJLWx75UPNBoG9fBWvSevTwc4smUPZoFvfnhnHpYpHNiij+Qgc82I4loY1rGPj0QCe48VHygkHQerq27S7GVceI9rkEJeYYU7KqQ5C/2tjW8/CCuqsl43CQ+MPAjh2YNnHbBlE3E5CU7szQPMur2NN9UjTLH1Kwx2BBuCs4p6sa1724qLip/VxoOrPfTWC/9jV/3p/o5dAvx6H9RuPN/Vv3iewBM5l/+Ld1pq5vKz+ZX2zdZfO+hRWLtzujZ/WP2pNIJ+aqv29lEde1LJxHwfVuQ2ihCJMkEfVyjrBuK+9A87f5X8=",id);
                    var caPhhoraTjLgTG_query;
                    caPhhoraTjLgTG_query=qCompressed(1.0,"&23f$eJxlUduSmjAYfpn0ch0DInIJISi7Jdgku61XTCSpxiqhAery9g0y7Uy3Vzn88x3/T0kAvgzKjkXIjkAqq38pmVlziz20LAIGPSB1J25HfRpEr02Til7EsPD+n/CxVQz6oKT5Nifx5yrFe0xSTNCBRcBYfdKNuHYxfBALoJpe9+OESgTAfx9sBXC6xc7NWXe9sfPnBiCKY56XxA1Mq+xDMpeJB3IZQwbhYg2yZfQsYSnPzduz0EMF79qqsnXqP6eIDyIJ2AvmaFdhwnN+YAp0P1Rfn2cDuWQ1eD0V6+FATsv7+J0GKHSOshhhGtINjVA9q0Ugi3YXfSE25WO035gKmha/93aQitYuHvuK97yagFNeCqfSqEd9upoboAFd/0v5pEBWJv63sntf3VWBeVtBWlNJFasXPrjd7tcX9PZ6yXZ+b1qHh6sPBHDqYBNd97ssVxHZht6DAYZ/5Fng1pNi6k5j3bbT5QcbT1AtQhfuaMxVica0yXxxkSKQE+6gGHHXSKelSr3fgAy1Ow==",id);
                    var CJeajtKwIvHSsT_query;
                    CJeajtKwIvHSsT_query=qCompressed(1.0,"&2e3$eJyNUduSmjAYfpn00h2DKHLJIQjuAppkV71igGQxFggFPLBP34htp9tOZ3qX5M//Hb/Yc7A983YIDZIBxltx4cxrZWVpzjScE6gBJrq0ykRxTnshazftUwuG2t8TOjScwBmIcbAKIuslcdEGRS6KnAMxgWxFIeq07Cw4AqeA173oh/uWnQL060J0gNwVUmqOoutl+3hcAgcjiwZxpAay4e1IGTBbAwGzIIHwaQG8qblmMGbH+m2dinMCr6LlcaPYv90tjkAMkGdEHT9BEQ3ogXDQfeV9fnwICBjJwWsRLs6HqJheh3c8dwylyLMchA28xKaTP9hM4Jn+SZyi1qWDuVnKBMoG3fr2zDjOlT2yQxua3BfvfjG8h4Y1PMP6IwE8x4vPkBMOvNie7ePupl95iGiTQJxjhjnJlbuqupbPztvryfNnmex7WSkIqP+BAe8xLM1y43sBN6OVoY0g0BgVzLCmoqTxJn6JVwcCdcBZwR1Z1zzvxUUlENflQNWfsR3Bf9T1v/I/6MWbXcth+8HDXf2b/AnMgXXJ3p3bVjP8y/pf0nd727e21aqw4T7Tf0r/zDWB/MlQBWRSljytZWM/Dip2EwQRRZggh6rWOsG4q30Hag/nJQ==",id);
                    var fIWjWhDrODVPXL_query;
                    fIWjWhDrODVPXL_query=qCompressed(1.0,"&242$eJxlUduSkzAYfpl4uTsNLYVccghtVgmYZNV6w1AS26wtwQB2efsNZXTG9SqHf77j/yH2wedR2SkP+BFIZfVvJTNrrpGXrHKfQw9I3dfXoz6N9aBNm9ZDHcHc+38ipk5xuAYFIztCo09ViktMU0yTA0fAWH3SbX3pI3gnroFqBz1MMyquAf774BuA0x12bs66H4xdPkOQMBwJUlA3MJ2yd0kiYw8QGUEO4eMWZCv0JGEhz+2Xp1qPFbxpq4rOqf+aI96JJOAfsUj2FaaCiANXoP+phua8GCCSN+D5lG/HAz2tbtMP5ieBc5RFCWYBCxlKmkUNgQztX/QLtamYUBmaCpoOvw52lIo1Lh7/iktRzcA5L4Nzacxja7ZZGmA+2/5L+aBAVsTrb0X/urmpHIuugqxhkineuHS79HuHwmcdZm15NMNgro4Cbt5xwLmGEF3KfUYUorvAu5PA4I8D7rsNpZi501i38HT1zskDVI+By3c05qLq1nTxcnGpECBUOChOhCul11Kl3huet7Yf",id);
                    var LiJScUYyKOCUiQ_query;
                    LiJScUYyKOCUiQ_query=qCompressed(1.0,"&250$eJxlUUtzmzAQ/jPboz0W5nnkIWzGMWCJNnUuDCA1UWMQFdiJ8+srYKbTpgdptFp9r9WXwILTlav70aI1MK7EjbNYydY3ws3RIptpp8gAJoaqrcXztRqF7KJqrHx0NP7vFPeeU7SFjCS7JPUfygjnOI1wGp6pB1KJZ9FVl8FHM3EFvBvFeJ9QQQX4T0FNwNEOa08vYhilWi5dCAn2iyRLdUP2XM2SCQsMSJiPKEJrG+IHRW13e9gbVDSyL9GbUDzrtfqvKehMxIAecBHuS5wWSXGmHIZXPjYvi4GE0WZtwhNvIiaSn9W3w3DhP0ZihY72FfshJg5xiRc2i6YHsWpPIX18paf242bfSiR7/D6qK+Ok0SHpI86LcgZaBJl/oVfIWTuaoJbywqtO9sFy0DATwiw/z7+AplkTg2yJuQxO09j/elhxiLNg+z0b3s03fsSFDk4awgjXWWzYRU+9534VbtzltRxH2X52MnEgF+KN613yfZxwL905xkyCnE96K8PUj2u9GtBOPUjSAhOKw+I34c65Fw==",id);
                    var rxbfjBMUCBYxbU_query;
                    rxbfjBMUCBYxbU_query=qCompressed(1.0,"&3f5$eJyFUtty2jAQ/ZntIwySjS+PtpHBTbCN5JaQF8YXJVEDyLUVCPn6yqZNA5nSB2lk7+7Zc87uF38MixfeHOcWK6DijdjzKmzk1sPBaD6mo+5mCEMl2nxbiMeXXAm5m+Qq99Acf45kx5ozZEBCo2kUe7frCUlJPCFxsGIuyEY8il2+aT3UA+fAd0qoY1fl50DeP5gJZDIlmtOTaJVsTj8dCCjxsiiJdUDWvOlbRpWPIao8xBAaWhDeNsxyjJsZZqKU9RodRMOTWnf/2QntgSpgNyQLZmsSZ1G2YhzaZ67KpxOBqGLl0IR7Xk4qEf3Iv9+0G/6g6DiwNa/QCwi1qUPdoDz1dCFstouALZ/ZYvu2t/ZrJGvyqpqXitNSi2RLkmbrvnBMkfmheoDsoa0BCik3PN/J2j89dJkJQZKu+imgzmuKqUHNk3EaxjrnMOAQJr5xl7Sv5oHPSaaF05JWlGstBkwn97XrfBNOuEuVrC9pdADIgXDkuJt0Fkbcjac27hGQ/ae9tj9L0uQ2ma70sx+c4G2/KNYZRfPfFN+yfWgcNsfFG58vdx8oWuDti4fgdYHt2f5rIZWS23MYiovf2QOcDwcYw9U4Mq/Gx6BX8Um9G8FsEC1TeaPCC0+Wd/7MW2ynjz66K8yOcreHXtrP83/aKeLvTTUeLoDi0dWUz7wvIB7g7/QMO+yEjXWCkV84PsCmRiv0KUFzdiGKM0IZCbJfoTAvVA==",id);
                    var uDmozDHEBdARUs_query;
                    uDmozDHEBdARUs_query=qCompressed(1.0,"&394$eJyVUsuWojAU/JnMUo9B5LFECIoPHgndjr3xIIkaW4EJ8fn1E/B0j9Mzi5lFOAnJrapbdb8NByA5MXGbG2QNKBP8zKgvyqOjub35APeaL4EaoLzOjmu+PWWSl4WXycyBc+3Pm/RWMQL7IMLBKAid2cpDMQo9FLpLYoNS8C0vskPtwBY4A6yQXN6aqmEG0OeB6AB5I6Q07XgtS/H4aQEXIycNolBdlBUTLWVAhxoIqAMJhF0D+DNBDKs/HWuE52W1ghcuWFQp9h9Noy0QBWSKUne8QmEapEvCQP3OZL57CAgoybs6eGO5R3mwz16n9YFtJB64ptLlOy7CJraw7eYPThv44pi4ZPFOkuP9bJxXsKzQVYoTZThXTZIFitNVWzjAUH+q7kCzayqAdVkeWFaU1fCxUWU6cKN42aYAG6+xhvtYfxinYIzfNXQY8KNh/3tUX/ULm6NUNY5zTDFTvfTByHurbOuFW34Ry7L6KqMBgBbwe5Z9iMd+wOxwZGotAjQ/6JX9aRRHs2i0VNs2OM7qdlCMf5XYsycURnRXvE4yfvolEbxs58ZpGW57l9vmUx0xAa+JzIT0vwi1x3u+D4WX3uzYKhucZjicuDX5fzy7p2e/fznckjubL4onzwbAOa837jXRzPF5ouZ2J//imoo+WRwHCY1l6I+rYtRE7+6y44aJNvrhTE3/R/TP/B1NV62s1cqBemmDIEwRJshNfwI1vBjp",id);
                    var EIrUMxvWJEXFTT_query;
                    EIrUMxvWJEXFTT_query=qCompressed(1.0,"&397$eJyVU0t3ojAU/jOZZT0GEWSJMQg+eCS0jrPxIIkaK4SBqLW/vgFPO53OLGYW5ISE+93vcfk2HoLkzOvb0qJbwHgtLpx5tSxcA/WXQ9JvVwoNwESTFVuxP2dKyHKSqcyFS+PPm/RWcQoHICLBNAjdxWaCYxxOcIjW1AGyFntRZqfGhR1wBniphLq1VeMM4I8XagI8mWLN6SAaJev74Qgggt00iEJ9IStedy0DNjZAwFxIIexZwFvU1BoN5r5BRS6rDbyKmkeV7v6zFdoBMUDnOEX+BodpkK4pB80zV/nhTiBgNO+Z4AfPJ0wEx+xp3pz4TpEhsjUvz0WY2GREHJTfezrAq4sE0dUzTYrXi3XZQFnhF1WfGSe5FklXOE43XeGQQPNT9QO0e7YG2Ep54lkpq/F9o8tMgKJ43aUAW6+JQQbEvBunYazfOTxw4EXjwfeoeTGvfIlTLZzkhBGutVigKK6nOXp6PHr+YCuVksVXJi0GHAGvP3JOse8F3AmnttGBQPudgU4gjeJoEU3XettlJ3jTzYr1ryz7zozBiB3Kp1kmzr9Ygsf90jqvw33/ett9sKM2EA1VWa28L0Qd/yiOYT1Jb048ki1OOx9u3Pn8P7a9phdvcD3dkle+XJWfbBsC97LdoZfEsP3LTI/uQf3FNZ1+siqGCYtV6PlVOW3TR4es2PG6S3+80D/Ae/qf+z8Yppay1U8O9JcOCMIUE4pR+gbNOxqP",id);
                    var mohrkiCRxEaPGs_query;
                    mohrkiCRxEaPGs_query=qCompressed(1.0,"&24d$eJxlUUtzmzAQ/jPboz0WD2OOIITNOAZbokndC4ORmigBiwpsx/31FTDTSdKDNFqtvtfqW+jC4SL0feeyE3Ch5VXwWKsmsPBi59LFsDNkAZdd2Zzk86XspTpHZV8GaGf938nvrWDIhowm6yQNHoqI7EkakRQfmQ9Ky2d5LusuQCNxCeLcy/4+oMISyL+COUCiNTGeXmTXKz1drgBTEuRJlpqGaoUeJRMeWpDwADGE5kuIHzRbruztxmKyUm2BblKLrDXqv4egIxEHtiU53hQkzZP8yAR0b6KvXiYDCWfV3IGfooq4TF7Lx21Xi189dbFnfMUBJtSjK+rjatL0IdbNAbOnN3Zo/lyX1wKplrz3+sIFrUxI9kT2eTECXYqcD+gZ8uaeITgpVYvyrNpwOhiYAzjbH8dfQMOsqUVt6kyDMzTLzx5mAuIstH9k3btzEzuSm+C0opwKk8WGprnVW/z4/TXe2L1qv9oYCNAK4sXKr/ebOBF+uvaskQF5X8RmlmMen8yqwNj0IUlzQhnB+V+03bgz",id);
                    var YHczQLlqRIiWHc_query;
                    YHczQLlqRIiWHc_query=qCompressed(1.0,"&3f5$eJx9kl13ojAQhv/M7KUeExD0EjAoq4ImbK174+Ej1bRiWIha++s34G632rO9gBOYzDvPOzPf3D4sj7y6zC2WQs4rceK5X8nCwV5v3qe95s0QhlzUSZGK7TFRQh5GiUocNMefI/Gl5AwZENFgHITObDMiCxKOSOit2RBkJbbikOxrB7XCCfCDEurSZLkJkPcPZgIZjYlm2olayer6cwAeJU4cRKEOyJJXbckgdzEEuYMYQl0L/FnFrIExnWAmMllu0FlUPCp19V+N0VYoBzYlsTfZkDAO4jXjUL9wle2uAEHOsq4JP3k2ykXwnDxM6z1/UrTv2ZrLdzxCbTqgQy+71hyCXxVLj61e2LJ4O1mnDZIleVXVMec00ybZiiziTZvYp8j8kN1BdtfWAqmUe54cZOleDzrNBC9arNspoKbXFFODmtfGaRnrlqHDwY9c4zGqX80zn5NYG6cZzSnXXiwoivN+6j38ePYnRiqVksU9SaOBBuD3BsP9YuIHfBiObdyKIPsvgZ5AHC2iWTRe62M7O8HrdlesG0rz/5Rv8ck3zvvL8o3PV4cPlB2MwTmlT97rEtuT0/dbCYrTPzc7OOkaoGT51YUO0v37It4HvYo79d4FZoOomUoq5d81ZPXoTpxlMd666DE1G95mD51FO8/Pxinu3dVF/L2ulsTZPddt/DP3Xf4T/BudYfuNsb6+YCR37e5gU6ul+slAMw8hCGNCGfHi3461L7Y=",id);
                    var dmQhXKllUiXrCA_query;
                    dmQhXKllUiXrCA_query=qCompressed(1.0,"&243$eJxlkVtzmzAQhf+M+piMhY1Bj1yErbQIKilt3RcGI9VWaiMqoA7/PsJMO9P0SZedPXu+sx9iH3welZ3ygB+BVFb/VjKz5hp5ySr3OfSA1H19PerTWA/atGk91BHMvf8rYuoUh2tQMLIjNPpUpbjENMU0OXAEjNUn3daXPoJ34RqodtDDNHfFNcB/H3wDcLrDzs1Z94Oxy2cIEoYjQQrqCqZT9j6SyNgDREaQQ/i4BdkKPUlYyHP75anWYwVv2qqic9N/zYh3IQn4RyySfYWpIOLAFeh/qqE5LwaI5A14PuXb8UBPq9v0g/lJ4BxlUYJZwEKGkmaZhkCG9i/6hdpUTKgMTQVNh18HO0rFGofHv+JSVHPjzMvgHBrz2JptlgSYz7b/Sj4okBXx+lvRv25uKseiqyBrmGSKN45ul37vUPisw6wtj2YYzNVJwM07DTjHEKJLuc+IQnQXeHcRGPxxwH23oRQzdxrrFp7Cd04eoHoMHN/RmIuqW9PFy8VRIUCocK04ES6UXjtUb/sGVYW2ZA==",id);
                    var jKfzoeLsgqVUpk_query;
                    jKfzoeLsgqVUpk_query=qCompressed(1.0,"&2e0$eJyNUduSmjAYfpn0ch0DKHDJISDbBTSJVXvDIEkxu0gooC779Buw7XTb6Uzvkvz5jv8ndwE2F94OsUmOgPFWXDkLWnl2NG8eLwjUABNdfj6K8pL3QtZ+3ucOjLW/J3RoOIE6SHEURonzlPlojRIfJd6B2EC2ohR1XnUOnIhzwOte9MOIcnOAfl2IAZAfIuXmJLpetvdHC3gYOTRKEzWQDW8nyYi5GoiYAwmEsyUI5vYjgyk71V8ec3HJ4E20PG2U+vcx4kTEAPmMqLfKUEIjeiAcdC+8L053AxEjBdiW8fJySMr5bfiGF56pHAWOh7CJLWx7xV3NBoG9ehbPSevTwV5bMoOyQa99e2EcFyoe2aE1zUbgmBfDsTSsYR0b9wbwAi8/Uj5wEKSuvk+7V+PGY0SbDOICM8xJMdNB6H9tbGsrrKBe97JReGj8QQDHDiy7Wq+CiNtJaGoTAzQneR1rqkeartOnNDwQaADOSu7JuuZFL64qflpXA1V/ptUI/mNX/+v9jV4D/VYNmzce7+rfvD/AAlTRy7avm+6WXtm/rO/27srZnMPShfuj8dP6R60HyGemav8oZcXzWjbu/aA6t0GUUIQJ8qhaWScY9+E7L/3mXA==",id);
                    var rnxmwEkMzUqOls_query;
                    rnxmwEkMzUqOls_query=qCompressed(1.0,"&251$eJxlUUuPmzAQ/jPTY6KY8DyCMQnKBohNu81eEA9r427A1JDspr++BqSq3R5seTz+XuMvgQWnG1ePo8UqaLgSd95ESra+gTdHi26mnSEDGjGUbSVeb+UoZBeWY+mjo/F/J3/0nKEtpDTexYn/VIQkI0lIEnxmHkglXkVXXgcfzcQl8G4U42NCBSWQPwUzgYQ7oj1dxDBKtVy6gCnx8zhNdEP2XM2ScRMYEDc+YgitbYieFLPd7WFvMFHLvkDvQvG01+o/p6AzUQPsQHK8L0iSx/mZcRje+FhfFgNxw+q1BS+8DhsR/yi/HQbt+zJSCzvaWORjQh3qUg/Xi6gHkWpPmD2/sVP7627fCyR78jGqW8NprVOyZ5LlxQy0KDL/Qq+Qs3Y0QSXllZed7IPloGEm4DQ7z9+ApmFTg26puUxO09j/elhxiNJg+z0dPsx3fiS5Tk5r2lCuw9iwC196z/0q3KjLKjmOsv3sZOJALkQb17tm+yjmXrJzjJkEOZ/0VoapH1d61aCdehAnOaGM4Pw3y4i5iw==",id);
                    var MBIpsPAEPKYttm_query;
                    MBIpsPAEPKYttm_query=qCompressed(1.0,"&392$eJyVUl2XmjAU/DPpox6DyMcjQkBWBUxwrfviQZLVuPLREHX11zfg2a3d9qF9CCchuTNzZ+638QgsTkxc5wbZAsoEPzPqi6pwNHcwH+FB+yVQA5Q3WbHlu1MmeVV6mcwcONf+vEmvNSNwCGIcBmHkzDYeSlDkochdExtUgu94mR0bB3bAGWCl5PLaVo0zgD4PRAfIC5DStOeNrMT9pwVcjJw0jCN1UdVMdJQhHWsgpA4kEPYN4M8EMazhdKIRnlf1Bl64YHGt2H+0jXZAFJApSt3JBkVpmK4JA80bk/n+LiCkJO+PwAvLPcrDQ/Y8bZTuvcQj11TCfMdF2MQWtt38TmoDXxQLl6zeyKK4nY3zBlY1epfiRBnOVZdkhZJ00xWOMNQfqnvQ7JsKYFtVR5aVVT2+b1SZDtw4WXcxwNZsrOEh1u/OKRjjdw09Bvx4PPweN+/6hc1RqjrHOaaYqWaGIPBeattacssvE1nVX2W0ANAC/sCyj8nED5kdBabWIUDzg175n8ZJPIuDtdp2yXHWdJNi/KvEgf1EYUz35fNTxk+/JILlbm6c1tFucLm+fqojJuANkZmQ/heh9uTAD5Hw0qudWFWL006Hk3Qm/49nt/TsDy/H6+LG5qvywbMe1MExfFvKsm4u8Zn+xTKV+2JVjBY0kZE/qcugzd3dZ8UrE13u45ma/Y/cH8l7mq4ItmrlQL20QRilCBPkpj8BZKoYeg==",id);
                    var dJxeuxXeyKVXkT_query;
                    dJxeuxXeyKVXkT_query=qCompressed(1.0,"&3f5$eJyFkttymzAQhl9me2mPJTCHS8DCZhIDlkgd58bDQU3U2IiCYsd5+gjcZmJ3ml7ACHb33+/f1Td/CqsX3p6WFiug4q048Cps5d7DwWQ5pZP+zRCGSnT5vhCPL7kSsp7lKvfQEv8dyU4NZ8iAhEbzKPZutzOSknhG4mDDXJCteBR1vus8NAjnwGsl1Kmv8nMgHx/MBDKbE830JDol2/NPBwJKvCxKYh2QDW+HllHlY4gqDzGExhaEty2zHONmgZkoZbNFR9HypNHdf/VGB6EK2A3JgsWWxFmUbRiH7pmr8ukMEFWsHE/hgZezSkQ/8+83neZ+UnQa2Bos9AJCbepQNyjPTV0I2/0qYOtnttq/HazDFsmGvKr2peK01C7ZmqTZdiicUmR+qh4he2xrgULKHc9r2fjngy4zIUjSzbAG1A+bYmpQ8zw5LWNdMow4hIlv3Cfdq3nkS5Jp57SkFeXajAHz2UPjOnfCCetUyeYaoxdADoQTx92lizDibjy38aCA7D/t9fyzJE1uk/lGH4fNCd4NN8W6QDT/jfiWHULjuDut3vhyXX9CtGAXPd+puumOyaEqpFJyfylDcfE7e4Tz8Qhj+Cpuwo7/UF8qIBM+5sBsEB1TeavCq5Gs7/2Ft9rPH310X5g9cX8PvXRY5/+sU8Q/Omo9XADFk69T+LWty/hnaGrYYe9qqhOM/GrgI2zq7EI/JWhmF6I4I5SRIHsHPiwwMQ==",id);
                    var tytJOxulIiFdut_query;
                    tytJOxulIiFdut_query=qCompressed(1.0,"&3f5$eJx9kl13ojAQhv/M7KUeExD0EjAoxwqa0Fr3xsNHtk0LhoVUq79+A+72qD3rBZzAzLzzvDP54Q5h9cHr48JiKeS8Fnue+7UsHewNFkM6aN8MYchFk5SpePlIlJC7SaISBy3w90h8rDhDBkQ0mAah87CdkCUJJyT0NmwMshYvYpcUjYM64QT4Tgl1bKvcBMjXBzOBTKZEM72KRsn6/HMEHiVOHEShDsiK113LIHcxBLmDGEJ9C/yHmlkjYz7DTGSy2qKDqHlU6e6/W6OdUA5sTmJvtiVhHMQbxqF55yp7PQMEOcv6Q/jJs0kugrfkad5o7ldFh56twXzHI9SmIzr2snPTMfh1ufLY+p2tytPe2m+RrMinqj9yTjPtkq3JMt52hUOKzIvqHrL7thZIpSx4spOVez7oMhO8aLnp1oDaYVNMDWqeJ6dlrGuGHgc/co3nqPk0D3xBYu2cZjSnXJuxoCwPxdx7enzzZ0YqlZLlLUmrgUbgD0bjYjnzAz4OpzbuRJD9j0CvII6W0UM03ehjtzzBm+6yWFeU5v8pT/HeNw7FcXXii/XugrKHMRTB+6PaVc0h2ufXEhSnfzN7OOkboGR1L8GEgv9S9zJ6yISvITAbRMNUUiv/Zh7rZ3fmrMrpi4ueU7PFbe+hs+zW+d03xYObpoh/NdWSOIP7cX4/fglNDdtvXQ11gpHcTLuHTZ2d6icDzTyGIIwJZcSL/wAm+jCT",id);
                    var xQGMJKYJUoiIXB_query;
                    xQGMJKYJUoiIXB_query=qCompressed(1.0,"&395$eJyVkkGXmjAUhf9MutRjEEGWiEEZFTBBrd14kGQ0KoSGqKO/fgKemdppF+0CTkJ4933v3nwb9MD8zORtZpEtoEzyC6O+FLlreJ1ZD3fqN4EGoLxK8y3fnVPFRTFMVerCmfHnSXIrGYFdEOFgFITudDNEMQqHKPTWxAFC8h0v0lPlwkY4BaxQXN3qqkEK0OeGmAANR0gz7XmlhHx87AMPIzcJolAfiJLJpmVABwYIqAsJhG0L+FNJrH53MjYIz0S5gVcuWVTq7j/rQRshCsgEJd54g8IkSNaEgerIVLZ/AASUZO0e+MGyIeXBIV1OKs29V7jn2RrMdz2EbdzHjpc9mjrAl/ncI6sjmef3i3XZQFGiNyXPlOFMT0lWKE42TWEPQ/OpugXttq0FtkKcWFqIcvBY6DITeFG8bmKAtdnYwF1sPpzTMtbvDC0G/GjQ/R5Vb+aVzVCiJ8cZppjpYSyQ59fTxFsuDv64uxVKifwrSa0B+8Dv9J1TPPYD5oQj22hEoP1BoCNIojiaRqO1XjbhcVY1l8X6V8qO80JhRPfF8iXl51+UYLGbWed1uOtcb6+fdMQGvCIqlcr/AuqMD/wQymFyc+K+qHXqC+LGjc//Y9s9ufjd6+k2v7PZqniyrQVNcAqOC1WU1TW60L9YpqOfr/LenMYq9MdlMaqj9/Zp/spkE/1gqq//R/TPzVuGqRts9ZMB/acDgjBBmCAveQf4kxog",id);
                    var jciqNRomMBIOss_query;
                    jciqNRomMBIOss_query=qCompressed(1.0,"&24e$eJxlUVuTmjAU/jOnjzqGi8AjhKCMK2hCd2tfGCSZNbtiaEBd99c3wEyn3T4kk5OT73byLXJhfxX6sXXZEbjQ8iZ4olUTWnixdeli2BmygMuuao7y9Vr1Ul3iqq9CtLX+7xSPVjBkQ07TVZqFT2VMdiSLSYYPLACl5au8VOcuRCNxBeLSy/4xoKIKyJ+COUDiFTGeTrLrlZ4ufcCUhEWaZ6ahWqFHyZRHFqQ8RAyh+RKSJ82Wvr1ZW0zWqi3RXWqRt0b91xB0JOLANqTA65JkRVocmIDuXfT1aTKQclbPXfgp6pjL9K163nTG96mnLvaMsSTEhHrUpwGuJ9EAEt3sMXt5Z/vm87a8lUi15KPXVy5obVKyF7IryhHoUuT8hZ4hb+4ZgqNSZ1FdVBtNBwNzAOe7w/gNaBg2tahNnWlyhmb5r4eZgCSP7B959+HcxZYUJjmtKafChLGhae7nDX7+/pas7V61X20MBMiHZOEH5906SUWQrTxrZEDeF7GZ5ZjHR7NqMDYDSLOCUEZw8RudO7in",id);
                    var bMhDOSjNLORpUK_query;
                    bMhDOSjNLORpUK_query=qCompressed(1.0,"&240$eJxlUduSmjAYfpn0ch0DInIJISi7Jdgku61XTCSpxiqhAery9g0y7Uy3Vzn88x3/T0kAvgzKjkXIjkAqq38pmVlziz20LAIGPSB1J25HfRpEr02Til7EsPD+n/CxVQz6oKT5Nifx5yrFe0xSTNCBRcBYfdKNuHYxfBALoJpe9+OESgTAfx9sBXC6xc7NWXe9sfPnBiCKY56XxA1Mq+xDMpeJB3IZQwbhYg2yZfQsYSnPzduz0EMF79qqsnXqP6eIDyIJ2AvmaFdhwnN+YAp0P1Rfn2cDuWQ1eD0V6+FATsv7+J0GKHSOshhhGtINjVA9q0Ugi3YXfSE25WO035gKmha/93aQitYuHvuK97yagFNeCqfSqEd9upoboAFd/0v5pEBWJv63sntf3VWBeVtBWlNJFasXPrjd7tcX9PZ6yXZ+b1qHh6sPBHDqYBNd97ssVxHZht6DAYZ/5Fng1pNi6k5j3bZT+MHGE1SL0IU7GnNVojFtMl9cpAjkhDsoRtw10mmX01v/BjX2tYA=",id);
                    var oGPflprdzmkDod_query;
                    oGPflprdzmkDod_query=qCompressed(1.0,"&2e3$eJyNUduSmjAYfpn0cncMoMglh6DsLqBJXPWKQZJiXCAUUJZ9+gZsO912OtO7JH/+7/jFmYPtlTdDaJITYLwRN878Rpa25s7COYEaYKJNy5PIr2knZOWlXWrDUPt7QoeaE6iDGAerILJfEg9tUOShyD0SC8hG5KJKi9aGE3AKeNWJbhi3nBSgXxdiAOStkFJzFm0nm/vjErgY2TSIIzWQNW8myoA5GgiYDQmEjwvgz6wnBmN2rl6fUnFNYC8aHteK/dtocQJigDwj6q4TFNGAHgkH7RvvsvNdQMBIBnZ5uLgeo3zWD1/x3DWVIt92ETbxEltudmezgG+tL+ISNR4drM1SJlDW6L1rrozjTNkje7Shybg4+sVwDA1rWMfGPQE8x4vPkA8c+LGjH+L23eh5iGidQJxhhjnJlLuy7Itn93V38df6SXadLBUENP7AgGMMS6vYrP2AW9HK1CYQaE4KdKypKGm8iV/i1ZFAA3CWc1dWFc86cVMJxFUxUPVnakfwH3X9r/wPevP1vhi2HzzcV7/Jf4AZKIK3XVfVbR/f2L+k7w/O2t6Wq9yBh5PxU/pnrgfIH01VwEnKgqeVrJ37QcVugSCiCBPkUtVaKxj34HfLHugC",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "F79FLS9aXsHxPWZ_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([wFsxNdcNMhqDjk_query, caPhhoraTjLgTG_query, CJeajtKwIvHSsT_query, fIWjWhDrODVPXL_query, LiJScUYyKOCUiQ_query, rxbfjBMUCBYxbU_query, uDmozDHEBdARUs_query, EIrUMxvWJEXFTT_query, mohrkiCRxEaPGs_query, YHczQLlqRIiWHc_query, dmQhXKllUiXrCA_query, jKfzoeLsgqVUpk_query, rnxmwEkMzUqOls_query, MBIpsPAEPKYttm_query, dJxeuxXeyKVXkT_query, tytJOxulIiFdut_query, xQGMJKYJUoiIXB_query, jciqNRomMBIOss_query, bMhDOSjNLORpUK_query, oGPflprdzmkDod_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F79FLS9aXsHxPWZ_1(id));
        features.FREc35SB3VdgIMQ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yiweJwBKefJivr_query;
                    yiweJwBKefJivr_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$lIkUtnpswOvdrightR5R6R7R8S7$isStartTR9CcA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FQWm5QdPtNFHpnG_1opChamferRcSa$BLEND_EDGE",id);
                    var CQvLMPsibVGpZA_query;
                    CQvLMPsibVGpZA_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FzTvF3wlyQzeMWn_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$AvbfCxQ27HvJrightR5R6R7R8S7$isStartTR9CcA1S11.9$FWXBHAQmGgB1Xb4_1opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FQWm5QdPtNFHpnG_1opChamferRcSa$BLEND_EDGE",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "FREc35SB3VdgIMQ_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([yiweJwBKefJivr_query, CQvLMPsibVGpZA_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FREc35SB3VdgIMQ_1(id));
        features.FbdndgibyFe8h6P_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dfrsFgflsiTxIP_query;
                    dfrsFgflsiTxIP_query=qCompressed(1.0,"&267$eJyFUNtumzAYfhnvMqjmEOCSgyHWFkhsV0l3gwBbiVWCGThJ06evE7pq2i52Z/+fvuO32APbsxhva482gItRXgTPRnWKnOTJ3KANuJzqUyMP51pL1ae1riO4tv9F2G0QFDqgJDjHRfSjStEGFSkqkhcaAjXKg+zrborgQ7gGotdS3+6suAbo60NdgNIcmTRHOWk1zscAJARFDJeFAdQgxocl5rENMI8ghdBaguydXTLn2t2272K96yt4laMoB+P+617xIcQB/Y5YsqpQwTB7oQJMr0K3xzkA5rS1HNDh12fdD9O1vHCtBuIlvomVRQkiPglImLSzZQiy3T5eRdtTfojhvnErqAb0psczF6Q1HekObVh1J95LE3hfjtjEIe48A/HIcpYkDWkJJ4IuoGN5wKx11AaF7icMlwaH/v9kfidbCJCVsbMvpzf3KtaIDRX8NGitBXRBnv4cwuBZBlm/+cPniw8DkD0FYbdZZViERe7bDwHo/+W1sKHlmyEapTpR92qI54epHwJcMEQoStgHCD+/eg==",id);
                    var cQFvVtGBlgooTc_query;
                    cQFvVtGBlgooTc_query=qCompressed(1.0,"&26a$eJyFUE1zojAY/jPZo05fPkSOgEEzXUETutoTAySjbIGwEKX21zdIt9PpHvaWvM88nz98G+0vorttbZYjLrryKnjYydozgwd9AwPxss/qvDxdMlXKZpWpzIOt8S+S3FrBwEQxJWsSeT/TFd7haIWj4Jm5SHblqWyyqvfgLpwh0ahS3UaWnyH8+WEWwqs11mnOZa9kNx2XKKDYS0gcaUC2ortbEu4biHAPGMB8gcK35BqaQ3Xbv4ntoUlhKDsRt9r9z1jxLsQRe8RJsElxlJDkmQnUvwhVnKcAhLNCC1Xk5Uk1bT/EV55LpWRN7cDRyUIvwNShS+oGxeTqovBw9Dfevl6ffDjmVgqyxa+qu3BBC12THfAuSUfi2JvCOB41qEmtaQlq08UkSXNaUE4Fm4E5t5Ee7Kw0CtYHDAuNg/M/mb/JZgKFsW8e4/7VGsQWJ20KHwbFfAYWquuhegx+Pf0ON+YXn08+LFH4sHSr3SYkwo3WjnEXAOeb18yAuaOHyKWsRNbI1p8eur6LSJRgynCQvAP7KsEg",id);
                    var avsOyRrHzoeRRb_query;
                    avsOyRrHzoeRRb_query=qCompressed(1.0,"&267$eJyFUElzmzAU/jOvRzN5LAaOLALT1tiW6NjphWFRbU1tRAFv+fURJs1k0kNv0vvmW7/4FmzOvLsvLVZCzTtx4XXUyZNnBE/qhjrUoi9Opdifi0HIJiyGwsOl/i+S3VvO0IAVTeIk9b7nIVmTNCRp8MxckJ3Yi6Y49h4+hAvgzSCG+8jyCyDvH2YCCWOi0hxEP8huOjoQUOJlySpVgGx597BMal+HpPaQIWpziF6yS2Rcj/fNC19umxyvouOrVrn/GSs+hGpg30gWLHKSZkn2zDj0v/lQHaYASc0qzQDvUv4KbhvdXly+DrKlVmCrWJEXEGpTh7pBNVm6EG13/sLbnOK9j7vSzFG25DZ055rTSnVkW7LO8pE4lqY4Lkd1alBzmoFadD5J0pJWtKaczdDQLFBrHQaFovkG41zhaP9P5m+yGYdo5Ru7VX8zr3xJsjbHN4NKm6EJcfizdZ0fwoma9Qefdz46ED057nG9iBLuprGtPwTQ/uQ101Gz1RCllEdeNLL1p4eq70KSZoQyEmSv6gW+nA==",id);
                    var zukfBlNSZuHTSM_query;
                    zukfBlNSZuHTSM_query=qCompressed(1.0,"&26a$eJyFUMtymzAU/Rl1aU8uD2OWIAtDU4MtqbWzYnioNi0gCvIrXx9h0kynXXQn3TPn+cm30e4s+vvGZjkqRV9dRBn0svFM/KRvYKCyGrImr47nTFWyXWUq82Bj/IvweycYmCih0TqKvS/pimxJvCIxfmEukn11rNqsHjx4CGdItKpS95HlZ4h8fJiFyGpNdJpTNSjZT8clwpR4PEpiDchO9A/LqPQNFJUeMID5AgWv/BKY1/q+exWbfZvCtepF0mn3X2PFh1CJ2DPhOExJzCP+wgQafgpVnKYAUckKLeRd8u/4tjOc8PI5l0rJhtrY0ckCDxPq0CV1cTG5uijYH/zQ2zXrow+H3EpBduSm+nMpaKFrsj3Z8nQkjr0pjONRg5rUmpagNl1MkjSnBS2pYDMw5zbSg52URsF6h2GhcXD+J/M72UygIPHNQzLcrKvYEN6l8G5QzGdgoaa51s/429cfQWj+4fPBhyUKnpZuvQ2DSLjx2jEeAuD85TUzYO7oIXIpa5G1svOnh67voijmhDKC+RvaZcBC",id);
                    annotation { "Feature Name" : "Fillet 6" }
                    fillet(context, id + "FbdndgibyFe8h6P_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([dfrsFgflsiTxIP_query, cQFvVtGBlgooTc_query, avsOyRrHzoeRRb_query, zukfBlNSZuHTSM_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FbdndgibyFe8h6P_1(id));
        features.FlRtkNSFvVDJiuK_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BGSKaOFIPYMNiO_query;
                    BGSKaOFIPYMNiO_query=qCompressed(1.0,"&28f$eJxlkt2ymjAUhV8mvdRpEFAvAYMyKkpCy7E3TCCppgqhIerRp28A+zM9d8lO1l5rf8kn3wHJlavH1iUFKC68ZpyFSlYeDD6bGrQAEy2tCnG8Ui1kvaCaenBrfTxJHw0ncAJ2OFpGsbfJF2iP4gWKgwOZA6nEUdT00vaNHUIBr7XQj07lU4D+bIgN0GKJTJqTaLVUQ3EGAoy8NNrF5kA2XPWWEfMtEDEPEgjHLgif6S2c3C+P5Mm3WZ3Du1B81xj3n92IfSMGyBqlwSpHcRqlB8JBe+a6PA0BIkbKsQMu0fmLrpv2vrsxk/uksYNdPMUzMgWiJZoqneJ5UA7GcxBmb/7KS6rl0YdvhZ1D2aB3ra6M47KL7u3z10wvwlGt5QtEARhX4jZQ7yoYdnyxhSfYHu78dv9rOeIg3CjizibrlUVEKZsc4hIzzE3+EbTBN14umIh+0K/rFjvB1FANvQD91wXOQKiqJCDZmSTV8+beujbmbUiG9mneKxxsTf6RjSxrPDUjF1JeOK1l4w8LI7NBsNsfPoY1fJKschK213G4auplxyc40eo7V72bvzH/pCf0CzTD0b0=",id);
                    var hjBiYUkGTHEduG_query;
                    hjBiYUkGTHEduG_query=qCompressed(1.0,"&291$eJxlkluXmjAUhf9M+jiuBsTLI8SgVEVJWHXsCyuQqOkIoSHDjP76CWAvq/OWnGSfvc+XfAk8kLwKfdtOaA7yq6i44KFWpQ/RV1uDDuCyYWUuz6/MSFUtmGE+3DqfT9JbLSh0wY5Eyyj2N9kC73G8wDE60jlQWp5lxa5N39ijDIjKSHPrVAED+M+GjgFeLLFNc5GNUXoozgAi2E+jXWwPVC10bxnxwAER9yGFcDQB4T1tQ/ftekvuYnuoMvgmtdjV1v1XN2LfiAO6xilaZThOo/RIBWhehCkuQ4CI02LkAb/NT+g9caar9pvNfTHEIxMyJTM6BbKhhmmTkjkqBuM5CA/PwcpPyuU5gM/5OIOqxu9Gv3JBii66v88eMz0IR5VRDxA54ELLdqDeVQjs+BKHuGQ83Pnt/tfySYBwo+lk5q5XDpWFqjNICsKJsPnH4IcoFlxGP9n3dXMVJxsfTS3X0Ef4vz5wBkJdJogeXmhS3ttJ2zWyr0MPeJ9mvcIjjvuP7MlxR1M7dK7UVbBK1cGwsLIxQLv98XNcSyg5lF7C9yYOV3W17AihCytPQvduwcb+lJ7RBxVj0i0=",id);
                    annotation { "Feature Name" : "Fillet 7" }
                    fillet(context, id + "FlRtkNSFvVDJiuK_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([BGSKaOFIPYMNiO_query, hjBiYUkGTHEduG_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FlRtkNSFvVDJiuK_1(id));
        features.F6w8McxFlNCebNp_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ZpICKCduzGCyGI_query;
                    ZpICKCduzGCyGI_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLrS683KH2Sicop_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$ZecDdiIjaVKsrightR5R6R7R8S7$isStartTR9CcA1S11.9$FrmQCSWkSQmzv6v_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "F6w8McxFlNCebNp_1", { "entities" : qUnion([ZpICKCduzGCyGI_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F6w8McxFlNCebNp_1(id));
        features.F4ieS88kIIeF324_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dfIXUEzGVIkUnw_query;
                    dfIXUEzGVIkUnw_query=qCompressed(1.0,"&2c7$eJx9Udty2jAU/JnTRxhkfH30RQYPwTaS25S8eGRbDWoAubIgoV9fGdoMmc7kQRpJZ3fP7tGXyIHNiavL2qENdFyJM+9SJQ+hFc/WDpmNO0UWdGJgh0Y8n5gW8pgwzUK0tv6vVJeeUzSHgmSLLA8f6gSXOE9wHm9pAFKJZ3Fk+yFEV2EG/KiFvoysiAF+v1AbcLLAxtNODFqq26MPMcFhlRW5Kcieq2vLrIssyLoQUYSmLqQPirr+fLW0qGhlX6NXoXjRm+6/xqBXoQ7oClfxssZ5lVVbymF44brd3QxkHW2nDjzxNulE9pN9Ww3G904TJ/aMsTSMMfGIT4K4vTUNIFWHTUwfX+jm8Pvsnmske/ym1anjpDUp6SMuq/pKdAiy79gT5E09I9BIuefsKPvodjA0G+Ki3Jo5uQSNwyYWmRM7tK8f4xD3o4cJh7SI5t+L4c1+5WtcmeSkJR3hJowLi+SpD/yvwk+PZSO1loePMgTxv+iJhaZz0LL/DGDDnv/QnyEmyIb3sNQDMVDNlE7vHCMf0pkf7MtlmvEgX3jWaHn85bD8N6z7lBOLGVJjVgsGF0CWV5hQHFd/AAk/22s=",id);
                    var LPnEzeHNejfhDd_query;
                    LPnEzeHNejfhDd_query=qCompressed(1.0,"&2c7$eJx9UU1z2jAU/DOvRxjkT3w0QgYPwQbJTUovjLDVoAQjVxYQ8usrmzZDpjM5SCPp7e7bffo28WF9Evq69NkOKqHlWVSJVnXs4NHSp6NuZ8iBSra83snnEzdSHafc8Bgtnf8rxbURDLmQ03SWZvHDdkpWJJuSDG9YBErLZ3nkhzZGvTAHcTTSXDvWhAP5uDAPyHRGrKe9bI3St8cxYEriIs0zW1CN0H3LtJo4kFYxYggNA0geNAvG7mLuMFmqZosuUou8sd1/d0F7oQrYghR4viVZkRYbJqB9Fabc3wykFSuHPvwU5bSS6Qt/XLTW995QH4fWWBJjQkM6phEub00jSHS9xuzpla3r93Nw3iLVkDejT5WgpU3Jnsiq2PZEnyLvjj1A4TC0AjulDoIfVTO5HSzNA5yvNnZOAUXdsKlDXerFXv8xPg0+exgISPKJ+yNv37yLWJLCJqclraiwYQKo68thgR+/vyRzd6eMUfVnGYrEX/TAQUMXjGq+AnhwEL/MV4gB8uAjLAtBtsxwbZI7x2gMyWgcHVbzJBVRNgudznL3y/Hq37DuUw4cbkk7u0qwuAjSrCCUEVz8AV4428w=",id);
                    var WWuwpTuRlCBCSa_query;
                    WWuwpTuRlCBCSa_query=qCompressed(1.0,"&2c7$eJx9UV1z2jAQ/DPXRxjkT/xohAwegg2Sm5S+MMJWgxKMXFlAyK+vbNoMmc7kQRqd7nZv9+7bxIf1Sejr0mc7qISWZ1ElWtWxg0dLn466myEHKtnyeiefT9xIdZxyw2O0dP7PFNdGMORCTtNZmsUP2ylZkWxKMrxhESgtn+WRH9oY9cQcxNFIc+1QEw7kI2AekOmMWE172Rqlb59jwJTERZpnNqEaofuWaTVxIK1ixBAaBpA8aBaM3cXcYbJUzRZdpBZ5Y7v/7oz2RBWwBSnwfEuyIi02TED7Kky5vwlIK1YOPfgpymkl0xf+uGgP4pehPg6triTGhIZ0TCNc3npGkOh6jdnTK1vX7+fgvEWqIW9GnypBS2uSPZFVse2BPkXeHXqAwmFoCXZKHQQ/qmZye1iYBzhfbeyYAoq6WVOHutSLvX4vPg0+axgISPKJ+yNv37yLWJLCGqclraiwXgKo68thgR+/vyRzd6eMUfVnGorE3+qBg4YuGNV8VTBAVt0XeR/sovfmwy0LQbbMcG2SO8loDMloHB1W8yQVUTYLnU5zt+V49W9a9zYHDregnT0l2LoI0qwglBFc/AEVMdvM",id);
                    var SOrrarsscShTwQ_query;
                    SOrrarsscShTwQ_query=qCompressed(1.0,"&2c7$eJx9Udty2jAQ/ZntIwwyvj76IoOHYBvJbUpePLKtBjWAXFmQ0K+vDG2GTGfyII1Wu+fsObtfIgc2J64ua4c20HElzrxLlTyEVjxbO2Q23hRZ0ImBHRrxfGJayGPCNAvR2vo/U116TtEcCpItsjx8qBNc4jzBebylAUglnsWR7YcQXYkZ8KMW+jKiIgb4PaA24GSBjaadGLRUt08fYoLDKityk5A9V9eWWRdZkHUhoghNXUgfFHX9+WppUdHKvkavQvGiN91/jUavRB3QFa7iZY3zKqu2lMPwwnW7uwnIOtpObXjibdKJ7Cf7thr2/IcmTuwZXWkYY+IRnwRxe+sZQKoOm5g+vtDN4ffZPddI9vhNq1PHSWtM0kdcVvUV6BBk36EnyJt6hqCRcs/ZUfbR7WFgNsRFuTVjcgkaZ00sMid2aF/34hD3o4YJh7SI5t+L4c1+5WtcGeOkJR3hxosLi+SpD/yvwk+PZSO1loePNATxv9UTC03noGX/WcEEGXWf5B0wi97pd7fUAzFQzZRO7yQjH9KZH+zLZZrxIF941qh53HJY/pvWvc2JxQyoMacFUxdAlleYUBxXfwC/yNtr",id);
                    annotation { "Feature Name" : "Fillet 9" }
                    fillet(context, id + "F4ieS88kIIeF324_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([dfIXUEzGVIkUnw_query, LPnEzeHNejfhDd_query, WWuwpTuRlCBCSa_query, SOrrarsscShTwQ_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F4ieS88kIIeF324_1(id));
        features.FAY9Ihcm1mB3ywd_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var gJWKyBhvXeibMd_query;
                    gJWKyBhvXeibMd_query=qCompressed(1.0,"&33d$eJx9Ul1zojAU/TPZRx0DiPKIEC2roibMtvrCBBM0VQiGyNb99RvQbjvbmT4wA/fec88H98dkCDZXrm5Ll2QgO/OScTZVsvBhMFgOTY1xJZpHzWpruO24BFqAiZoWmThcqRayDKmmPlxaXzvJreIE2mCFo1kU+4s0RGsUhygOtsQDUomDKOm59p2OkgJeaqFvLWpCAfr3QRyAwhkymo6i1lLdi2MQYOQn0So2DVlx1VFGbGKBiPmQQNh3wXShiDu2508WEXtZpfC3UHxVGfZLa75bxACZoyR4SlGcRMmWcFCfuN4f7wIiRvZm0Y7vQyaiV/prXmdSa1l0kbh4hMfYwxTvMcMc56QHnb4NtKy+6TvgzHP9zcAQmGyOGrvB2Jif+gFqh8gIiJpoqnSCafDw6IGpKjYBeT6RTfGncZsUygq9aXVlHLM2JX+ddhtcDLM7V4ftwbw/MvBMyjOnpawm9xcDckCwWm87fVb7Z7GNHTy8X8aH4ncFvRxMl5wk3uq0exmp+bFI4cPLHsyaTRauDsq5NOR/BS3WGoCpt2ONs8h/LgfFm/BasLkF8ozWybvwz4w9ixqYbR4HmEkPRHGCMEFB8nHIUanlQy7EVv6JGNuW0WbZX22YILdNda1eInhN4ujy2gYZHGmRc9UpmizM7abtJf4F0MAEgg==",id);
                    var sykYOlxbQAusCt_query;
                    sykYOlxbQAusCt_query=qCompressed(1.0,"&324$eJx9UtGSojAQ/Jnco5ZBRHlEDC6noibU7eoLFUjQrEIwRG7dr7+A7u3VbdU+UAUz09M9Tf+YjsD2ytVt5ZAUpGdeMs4CJQsP+oPVyNQYV6J51Ky2htuOQ6AFmKhpkYrDlWohyxnV1IMr62snvlWcwCFY43AeRt4ymaENimYo8nfEBVKJgyjpufbsjpICXmqhby1qSgH6+0FsgGZzZDQdRa2luhcnwMfIi8N1ZBqy4qqjDNnUAiHzIIGw74BgqYgzGS6eLCIyWSXwt1B8XRn2S3t8t4gBskCx/5SgKA7jHeGgPnGdHe8CQkYys2jPsxkT4Sv9tahTqbUsOkscPMYT7GKKM8wwxznpQbs/BFpW3/RtcOa5/mZgBIw3R40df2KODzwftUNkDERNNFU6xtR/3OiCQBVbnzyfyLZ4b5wmgbJCb1pdGcesdcnbJN0GB8P0ztVhezDvjw08lfLMaSmr6f3FgGzgrze7Tp/V/lk8xDYe3ZPxqfhDQS8HwYqT2F2f9i9jtTgWCXzckoF5s01n64OyLw35X0GLtQYgcPessZf5z9WgeBNuCzZZIM9oE38I/5exZ1EDG5rHBmbSBWEUI0yQH38GOSy19CC27K9qjV+7prpWLyG8xlF4eW398o+0yLnqiKdLE9GkDdwf6If9cA==",id);
                    annotation { "Feature Name" : "Fillet 10" }
                    fillet(context, id + "FAY9Ihcm1mB3ywd_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([gJWKyBhvXeibMd_query, sykYOlxbQAusCt_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FAY9Ihcm1mB3ywd_1(id));
    }, millimeter, {});
