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
        features.FO9LJuib1eWyZZy_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFO9LJuib1eWyZZy_0 = { "5sdBLyci5KMv" : [0.0, 0.0, 1.0, 0.0, 0.0055, -1.0], "3GHAN43TqQbr" : [0.0, 0.0, 1.0, 0.0, 0.002250000000000002, -1.0] };
                    {
                    }
                    var qMHZjuCMlOimsg_query;
                    qMHZjuCMlOimsg_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FO9LJuib1eWyZZy_0", { "sketchPlane" : qUnion([qMHZjuCMlOimsg_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "5sdBLyci5KMv", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "3GHAN43TqQbr", { "construction" : false, "index" : "0" });
                    {
                        var hMYaTwlGfCXfRJ_query;
                        hMYaTwlGfCXfRJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "5sdBLyci5KMv.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5sdBLyci5KMv.center", "externalSecond" : qUnion([hMYaTwlGfCXfRJ_query]) });
                    }
                    {
                        skConstraint(sketch, "9T4hVhD7eIjk", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "5sdBLyci5KMv", "length" : { 'value' : try(11 * millimeter), 'expression' : "11 mm" }.value, "labelRatio" : 1.554100153167936, "labelAngle" : -1.5253219435833492 * radian });
                    }
                    {
                        skConstraint(sketch, "3GHAN43TqQbr.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3GHAN43TqQbr.center", "localSecond" : "5sdBLyci5KMv.center" });
                    }
                    {
                        skConstraint(sketch, "SUfn05GYqKVK", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "3GHAN43TqQbr", "length" : { 'value' : try(4.5 * millimeter), 'expression' : "4.5 mm" }.value, "labelRatio" : 1.3548965192964417, "labelAngle" : -0.2970573906780578 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFO9LJuib1eWyZZy_0);
                    skSolve(sketch);
                }
            };
        try(features.FO9LJuib1eWyZZy_0(id));
        features.Fw63nOXcWXwYQEG_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var PHjfssxwCmNdBc_query;
                    PHjfssxwCmNdBc_query = qSketchRegion(id + "FO9LJuib1eWyZZy_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "Fw63nOXcWXwYQEG_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([PHjfssxwCmNdBc_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fw63nOXcWXwYQEG_0(id));
        features.FVn92blfgunPNvL_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFVn92blfgunPNvL_1 = { "dnkyDvSbE8Ce" : [0.0, 0.0, 1.0, 0.0, 0.0037500000000000003, -1.0] };
                    {
                    }
                    var maFcKVXRQlMKXC_query;
                    maFcKVXRQlMKXC_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FVn92blfgunPNvL_1", { "sketchPlane" : qUnion([maFcKVXRQlMKXC_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "dnkyDvSbE8Ce", { "construction" : false, "index" : "0" });
                    {
                        var tkvFHiCTSKgeNi_query;
                        tkvFHiCTSKgeNi_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "dnkyDvSbE8Ce.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "dnkyDvSbE8Ce.center", "externalSecond" : qUnion([tkvFHiCTSKgeNi_query]) });
                    }
                    {
                        skConstraint(sketch, "c3qGZUQJu8Dw", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "dnkyDvSbE8Ce", "length" : { 'value' : try(7.5 * millimeter), 'expression' : "7.5 mm" }.value, "labelRatio" : 1.3589525821986157, "labelAngle" : -0.6326116918529335 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFVn92blfgunPNvL_1);
                    skSolve(sketch);
                }
            };
        try(features.FVn92blfgunPNvL_1(id));
        features.F5XOlrNeX51i0hO_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ibboOjnwpelORz_query;
                    ibboOjnwpelORz_query = qSketchRegion(id + "FVn92blfgunPNvL_1", true);
                    var ZLMJAaDyYHepXn_query;
                    ZLMJAaDyYHepXn_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvC0M5R4R5R6R7R8RaRbRcRdSc$3GHAN43TqQbrR4C6S4$BODYR6R7R8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "F5XOlrNeX51i0hO_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ibboOjnwpelORz_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([ZLMJAaDyYHepXn_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F5XOlrNeX51i0hO_1(id));
        features.FndXb3Nt8MAJxbM_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var aZKYDHDHPDhRJX_query;
                    aZKYDHDHPDhRJX_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvR4R5R6R7S7$isStartFR8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FndXb3Nt8MAJxbM_1", { "entities" : qUnion([aZKYDHDHPDhRJX_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.7 * millimeter), 'expression' : "1.7 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FndXb3Nt8MAJxbM_1(id));
        features.Fcrl8gCnZ8coE4w_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFcrl8gCnZ8coE4w_1 = { "59hhqXdNeCsL" : [0.0, 0.0, 1.0, 0.0, 0.00575, -1.0], "F0uGtYrBbCqp" : [0.0, 0.0, 1.0, 0.0, 0.00525, -1.0] };
                    {
                    }
                    var phwqTfToFKMYPz_query;
                    phwqTfToFKMYPz_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "Fcrl8gCnZ8coE4w_1", { "sketchPlane" : qUnion([phwqTfToFKMYPz_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "59hhqXdNeCsL", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "F0uGtYrBbCqp", { "construction" : false, "index" : "0" });
                    {
                        var wfEETMRPTyoegj_query;
                        wfEETMRPTyoegj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "59hhqXdNeCsL.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "59hhqXdNeCsL.center", "externalSecond" : qUnion([wfEETMRPTyoegj_query]) });
                    }
                    {
                        skConstraint(sketch, "F0uGtYrBbCqp.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "F0uGtYrBbCqp.center", "localSecond" : "59hhqXdNeCsL.center" });
                    }
                    {
                        skConstraint(sketch, "cZe8l9SLeumg", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "F0uGtYrBbCqp", "length" : { 'value' : try(10.5 * millimeter), 'expression' : "10.5 mm" }.value, "labelRatio" : 2.473130624946473, "labelAngle" : -0.13413647537177187 * radian });
                    }
                    {
                        skConstraint(sketch, "t44aDUSifGr8", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "59hhqXdNeCsL", "length" : { 'value' : try(11.5 * millimeter), 'expression' : "11.5 mm" }.value, "labelRatio" : 1.3326724695898233, "labelAngle" : -0.3022200548146187 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFcrl8gCnZ8coE4w_1);
                    skSolve(sketch);
                }
            };
        try(features.Fcrl8gCnZ8coE4w_1(id));
        features.FRU21liPlKNBfhd_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var KwXQvEHsBWbfxl_query;
                    KwXQvEHsBWbfxl_query = qSketchRegion(id + "Fcrl8gCnZ8coE4w_1", true);
                    var JtzRzIlbYnKZft_query;
                    JtzRzIlbYnKZft_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvC0M5R4R5R6R7R8RaRbRcRdSc$3GHAN43TqQbrR4C6S4$BODYR6R7R8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FRU21liPlKNBfhd_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([KwXQvEHsBWbfxl_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([JtzRzIlbYnKZft_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FRU21liPlKNBfhd_1(id));
        features.FCtJCeIgBk8BAyl_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var FXCMonVCqKYmlG_query;
                    FXCMonVCqKYmlG_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcrl8gCnZ8coE4w_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$59hhqXdNeCsLR4R5R6R7S7$isStartFR8CbA1S11.9$FRU21liPlKNBfhd_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "FCtJCeIgBk8BAyl_1", { "entities" : qUnion([FXCMonVCqKYmlG_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FCtJCeIgBk8BAyl_1(id));
        features.FcXLDUc21NxHga9_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RcJqjFRAwFEWaP_query;
                    RcJqjFRAwFEWaP_query=qCompressed(1.0,"&22a$eJxlUNuSmjAYfpn0cncMiMplDMGldYMmmap7wwSSamZdwgbQ8vYNMtPp4e4/zHf8so7AvtdueI14CZR25qZV6uwHCvDM32AAlGnlR2nOveyMrRPZSQRfg/8/Ymg0hyHIWbbJKNoWCdkRmhCKTzwG1pmzqeW1RfBBLIGuO9MNI2otAfm98DkgyYZ4NxfTdtZNxxXAjCCR5dQ/bKPdQzJT6wBkCkEO4fMCpHm8/dqbEurD8PY2FLO7cTpvvPrnGPFBpAD/RgR+KQgVmThxDdp33VWXyUCmeAXCzQui81B87kvHIrz0jlKECVuyFYtxNanFIL0vwjo/Vofj/bQnm2JmG/Kzc73SrPLx+IHsRDECfd4Fg2NpLGAhm08NsIgt/qZ80iD9XsdBef1x7usdvW0LyCqmmPamVP0+JDdekhXWHgrnI5YvgWl5J12X/kEDfRPRMb86qo8RNLNLPvKMFaLdw9A/0k9QPS99oNLaq5a1bdbT4DExyKggjBMsfgEzU7Ar",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "FcXLDUc21NxHga9_1", { "entities" : qUnion([RcJqjFRAwFEWaP_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try((7.5 - 4.5) / 2 * millimeter), 'expression' : "(7.5-4.5)/2 mm" }.value, "width1" : { 'value' : try(((7.5 - 4.5) / 2) * millimeter), 'expression' : "((7.5-4.5)/2) mm" }.value, "oppositeDirection" : true, "width2" : { 'value' : try(0.8 * millimeter), 'expression' : "0.8 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FcXLDUc21NxHga9_1(id));
        features.FltYqapenevjFIG_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var BrKiWqUOxDylcD_query;
                    BrKiWqUOxDylcD_query=qCompressed(1.0,"&28e$eJxlUttyojAYfpnsZTsGBOWSQ1B2FTRhK/aGCSRqpkpoAC1v34DOdnd7l/z/fMfkh2eBbcdVv7ZJAYozrxhnoZIXF/qTtaVnjCtxfcyMcQYNwERDL4U4drQVsgpoS124Nr5v0r7mBJogwdEiit1VHqANigMU+3viAKnEUVT03DzEKOBVK9p+QHkUoD8XMgUoWCDt5iSaVqr7cA58jNw0SmK9kDVXo2TEPANEzIUEwmcbhImz+tmJAvJd//ra55ObUDyptfr7EHskYoD8Qqm/zFGcRumecNC88bY83Q1EjJTAXCzdeGqm79tCYdufa0eh6yM8xw6m/kPNAeHNNqskK3fZbb9Fi3wia/TRqo5xzHQ8skObNB+AOq+NjaE0bOIptu4NYBvP/qV8OoDwpXKM4nw4dtUmvq5yiBnm+KBNseqtD66kQHOfayi0BiyZAdGQlqo2/IsGzkBoZclZxTyzoJickoFnqNDdjIb+k36C/HmmAxVSnjmtZO3dDxrjgChOESbIT7++TFS10oUYOt8j6FbKbBX8Lg0YfyyP1MmhrP0TvRy4GlvxVvpL5MMDfwKTi9B3",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "FltYqapenevjFIG_1", { "entities" : qUnion([BrKiWqUOxDylcD_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FltYqapenevjFIG_1(id));
        features.FtLBpDb8WE1Y8ts_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CwuCcJRrAsgYSq_query;
                    CwuCcJRrAsgYSq_query=qCompressed(1.0,"&2c4$eJxlUt1yojAYfZnsZTsEBOESQlB2FTRhV+0NE0jUTJXQiFrevkGd7nZ7k0lO5nznZ74fkQuWZ6H7uUcrUB1EwwVPtDqGEFlz12BcaHl5YPYNgzbg8sSOldydWSdVE7OOhXBuf/8p+lZQ6ICcpJM0C2dljBc4i3GGNjQASsudbNjh9BBjQDSd7PqBFTGAPx90BHA8wcbNXp46pe+gDxDBYZHmmflQrdA3yZRHNkh5CCmEzx5I8mD28ywrKFb9y0tfWlepRd4a9bch9m0QB/QXLtC0xFmRFhsqwOlVdPX+biDltAbOZBpmI6d4W1aaeMg3jpIQYeKTgDD0UAtAcvWcJl/Xq/V1s8ST0lItfu/0mQvCTTy6wouiHIgmr0fsoTTikBFx7w0Qj4y/jnzaguRPE9jVYbs7N4vsMish4USQrTHFm9c+vtAK+0gYKnQHLh0DeaId013yzxg4Bom7zg86E2sXSmufD3OGCsPFzdB/0k9QPI9NoEqpg2CNaqP7xXACkGYFJhSj4u/KpE2nHhnup01s69MTYcR2jG3of4F8M20EUL7YfA9uuqzXs/h3bcPsfbpjQQlVi/bsuBX61mU0M4tUDmvxAaAF3vA=",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FtLBpDb8WE1Y8ts_1", { "entities" : qUnion([CwuCcJRrAsgYSq_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FtLBpDb8WE1Y8ts_1(id));
        features.FuK7miR5nyOdY7F_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var IWMHOZuaAalosN_query;
                    IWMHOZuaAalosN_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvC0M5R4R5R6R7R8RaRbRcRdSc$3GHAN43TqQbrR4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbS8$CAP_FACE",id);
                    var wFLHUeTINykqWa_query;
                    wFLHUeTINykqWa_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$3GHAN43TqQbrR4C6S4$FACER6R7R8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Draft 1" }
                    draft(context, id + "FuK7miR5nyOdY7F_1", { "draftFeatureType" : DraftFeatureType.NEUTRAL_PLANE, "neutralPlane" : qUnion([IWMHOZuaAalosN_query]), "draftFaces" : qUnion([wFLHUeTINykqWa_query]), "pullDirectionEntity" : qUnion([]), "partingEdges" : qUnion([]), "hintFaces" : qUnion([]), "partingLineSides" : PartingLineSides.ONE_SIDED, "alongPull" : true, "angle" : { 'value' : try(6 * degree), 'expression' : "6 deg" }.value, "pullDirection" : true, "secondAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondPullDirection" : true, "tangentPropagation" : true, "referenceEdgePropagation" : true, "reFillet" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FuK7miR5nyOdY7F_1(id));
        features.FWClScstwXWcJ2p_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yWQVQxhcLmzbDG_query;
                    yWQVQxhcLmzbDG_query=qCompressed(1.0,"&2c8$eJxtUsuSojAU/ZnMsrsICMoSISgzCnbCjNobKpComUaCMWrz9x3QmlfPKsm9de555H6ZuuDlwlW39EgJypo3jLNYyWMAQ2vpYWs4XdNjXInro2cPNWgDJs70WIr9hWohm4hqGsCl/bmTdy0n0AEZTmZJGiyKCK1QGqE03BIfSCX2oqH1+UFGAW+00F2PmlKAfj3ICKBohoyagzhrqe7FCQgxCvIkS01DtlwNlAmb2iBhASQQPnsgzvzF14soIV93r69dYd2E4llr2E+9/WEQA+QbysN5gdI8ybeEg/Mb19XhLiBhpALObB6kIyc/vZQKe+HEKIqDEOEJ9jENH2w+iG+e02Sbar25bV/QrLBki961ujCOmbFH1miVFz1wCNnuQ8MOHmH3ngD28PjvkU87EP9ofLusd/tLs0qviwJihjneGVGseeuiKynRJOQGCt0eS8ZAnImmSsd/jIFjELubrFYp37hQWIesn9NHGKwGQf9QP0H+PDaGSilrThvZTu8Xg/FBkuYIExTmv1cnabQMIIb+ZwsmlWqziL5XNkzf53vqF1C24YEed1wNqUwXZiWK/oOxXWGb/ScF28iv9fZEW97w6884mQ0xONYHImvhaQ==",id);
                    var XbJBWoYTwbNeQB_query;
                    XbJBWoYTwbNeQB_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$3GHAN43TqQbrR4R5R6R7S7$isStartFR8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbS8$CAP_EDGE",id);
                    var ilWPfxRbSWvmpH_query;
                    ilWPfxRbSWvmpH_query=qCompressed(1.0,"&212$eJxlkc1SgzAUhV8mbp0GCi3LQENFC9gbZmzdMIFEm9EChtTK2xuodpxxmftzzndPbkIPbU9SD6nPKlS9y0ZIEev2SHA0szXsIKF6fqzU64kb1TYrbjjBqfO/UwydZNhFOSTrJCObckUfabaiWbRnAWq1elUNf+8nYY9xJBujzDBuhRzR64PNEV2tqaU5qN60+lJcoggoKZI8s422k3qyTETooEQQzDC+9VGcB5v7k6qwfBqen4dydlZa5p11/xhPnIQEYg+0iO5KmhVJsWcS9W/S1IcLQCJYjbxehJuhVt5D+gke+LCAJVsg1TPDtYkhiOqLY4Dis+82+a5+2p33W7ouZ21Hv4w+CQn1yEwey59jfqJNGtNeogU8xggOuDAnDuDZGMuvHQRQQQ0CpOVx13ckm7vFx7bS4EULm1BMIjrN4bnlAexf7abOVeUPaSN2lZuZZUruv6q0xG0XHfjxRWq7ylG4sV81sX4DFwupRg==",id);
                    var vsCHoAkbLRLqwv_query;
                    vsCHoAkbLRLqwv_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvR5R6R7R8S7$isStartFR9CcA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FndXb3Nt8MAJxbM_1opChamferRcSa$BLEND_EDGE",id);
                    var WAlSFiwBYMSZDj_query;
                    WAlSFiwBYMSZDj_query=qCompressed(1.0,"&28e$eJxlUttyojAYfpnsZTsGBOWSQ1B2FTRhK/aGCSRqpkpoAC1v34DOdnd7l/z/fMfkh2eBbcdVv7ZJAYozrxhnoZIXF/qTtaVnjCtxfcyMcQYNwERDL4U4drQVsgpoS124Nr5v0r7mBJogwdEiit1VHqANigMU+3viAKnEUVT03DzEKOBVK9p+QHkUoD8XMgUoWCDt5iSaVqr7cA58jNw0SmK9kDVXo2TEPANEzIUEwmcbhImz+tmJAvJd//ra55ObUDyptfr7EHskYoD8Qqm/zFGcRumecNC88bY83Q1EjJTAXCzdeGqm79tCYdufa0eh6yM8xw6m/kPNAeHNNqskK3fZbb9Fi3wia/TRqo5xzHQ8skObNB+AOq+NjaE0bOIptu4NYBvP/qV8OoDwpXKM4nw4dtUmvq5yiBnm+KBNseqtD66kQHOfayi0BiyZAdGQlqo2/IsGzkBoZclZxTyzoJickoFnqNDdjIb+k36C/HmmAxVSnjmtZO3dDxrjgChOESbIT7++TFS10oUYOt8j6FbKbBX8Lg0YfyyP1MmhrP0TvRy4GlvxVvpL5MMDfwKTi9B3",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FWClScstwXWcJ2p_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([yWQVQxhcLmzbDG_query, XbJBWoYTwbNeQB_query, ilWPfxRbSWvmpH_query, vsCHoAkbLRLqwv_query, WAlSFiwBYMSZDj_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FWClScstwXWcJ2p_1(id));
        features.FVZvKY8Ic78QmFc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YCxgioMaAVThtN_query;
                    YCxgioMaAVThtN_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvC0M5R4R5R6R7R8RaRbRcRdSc$3GHAN43TqQbrR4C6S4$BODYR6R7R8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Transform 1" }
                    transform(context, id + "FVZvKY8Ic78QmFc_1", { "entities" : qUnion([YCxgioMaAVThtN_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(-1 * millimeter), 'expression' : "-1 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FVZvKY8Ic78QmFc_1(id));
        features.FzgPJAK29af1wAR_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFzgPJAK29af1wAR_1 = { "6MMMkoBUzqRD" : [0.0, 0.0, 1.0, 0.0, 0.006750000000000001, -1.0], "nMAcJjISf0RV" : [0.0, 0.0, 1.0, 0.0, 0.0037500000000000003, -1.0], "JwcfeibOypaU" : [-0.09762494286306936, -0.1177833659604698] };
                    {
                    }
                    var xxtEfTJpALqJDy_query;
                    xxtEfTJpALqJDy_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "FzgPJAK29af1wAR_1", { "sketchPlane" : qUnion([xxtEfTJpALqJDy_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "6MMMkoBUzqRD", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "nMAcJjISf0RV", { "construction" : false, "index" : "0" });
                    {
                        var nRSkglJVoVgYHQ_query;
                        nRSkglJVoVgYHQ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "6MMMkoBUzqRD.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "6MMMkoBUzqRD.center", "externalSecond" : qUnion([nRSkglJVoVgYHQ_query]) });
                    }
                    {
                        skConstraint(sketch, "nMAcJjISf0RV.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "nMAcJjISf0RV.center", "localSecond" : "6MMMkoBUzqRD.center" });
                    }
                    {
                        var svxkfDeXAOBfEl_query;
                        svxkfDeXAOBfEl_query=qCompressed(1.0,"&26c$eJxlkFGTmjAUhf9M+uiOARF4hBhYqoAmdFZ9YQLJSqYswYBr+fcFmbqd9i0399xzv3O/+RY43IQeYosWgAstPwUPtPrwDLSM1xQagMuOfRTycmO9VM2G9cyDsfF/JxtaQaEJUhKFUeLt8g3e42SDE3SiLlBaXmTD6u5hbFEGRNPLfpimfAbws6ArgDchHmkq2fVKz58OQAR7WZQmY0O1Qj9WRtw3QMQ9SCF8WYMgdXffb7KA4m04n4d8eZdapO24/TpFfBhxQLc4Q685TrIoO1EBup+iL6sZIOK0BFbH/d1QSmsbf06sxCJrYhOHuKQgJeFEjCIzfPWSlZldD4UmFrJH7MBDeNJRG8iO9kz3GXFROdO5ILivzSY9lm/H++mAw3ypWvyr1zcuSDnl8/b55DCdncDpxMQgJlnN9/pi+GO4ECAode1cUHN2SoVX9xw+6Sy3qq5HngjU7f6JAPlTFSxvYX/SfoGu7aiAswTaf2EvoAMC8sOAtdzX28R/r/hjDWRfA7N4Ad9f7DFmoVQtWKNaf36M4SwQYxLi3/XexFQ=",id);
                        var vcQLjBELYvFZzb_query;
                        vcQLjBELYvFZzb_query=qCompressed(1.0,"&24f$eJxlkV9zqjAQxb/M9rEdA0blkT/BcqtBk0zVvjBAUs3UAg2gl29fwKkzt/ctye4557ebBw/DtlWmW2OegVRGX5QMTfnpWv5kPePIAqnr9DPTxzZtdFkEaZO6aG39XxFdpTiyIWbRMqLuKgnIhtCAUP/AHSiNPuoiPdejMeYpqKLRTTeovBTI/cKnQIIl6WlOum5Kc3tcgM+IK6KY9oWyUmaMjKRnQSRdxBF6mkEYO6s/rc6Q2nVvb10yuWqj4qpP/xpGHI0k8Bci/OeEUBGJA1dQf6gmP90AIslzwLX0Vl2u8cv6MrAyzGZszhbMYRnLmWSqb7KXzy6d2uJrmxmG/XmPHbo+Gfr4HHTNm9Q0gjl+fqNzILzO7CLe57v99bAly2RSVuRvY1qpWD7M526SwWFMRMOKmcVsNnXRvww/ho8KwtfCsbLz+7EtNvSyStCdThYfXXDhGVn4qpei31q0gBDv47Ohao+RnpziQdx/Ct+RjRg5fiU+IvU076fIyvKs0qKsvNuhVzkQUUEYJ774BjQ9u7M=",id);
                        skConstraint(sketch, "eh1dqBwjKwrM", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(svxkfDeXAOBfEl_query, vcQLjBELYvFZzb_query)]), "localSecond" : "nMAcJjISf0RV" });
                    }
                    {
                        var vlElqkZUbjAxEd_query;
                        vlElqkZUbjAxEd_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcrl8gCnZ8coE4w_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$59hhqXdNeCsLR4C6S4$FACER6R7R8CbA1S11.9$FRU21liPlKNBfhd_1opExtrudeRbSa$SWEPT_FACE",id);
                        var htKaXxbCOYfsNM_query;
                        htKaXxbCOYfsNM_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcrl8gCnZ8coE4w_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$59hhqXdNeCsLR4R5R6R7S7$isStartTR8CbA1S11.9$FRU21liPlKNBfhd_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "JwcfeibOypaU", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(vlElqkZUbjAxEd_query, htKaXxbCOYfsNM_query)]), "localSecond" : "6MMMkoBUzqRD", "direction" : DimensionDirection.MINIMUM, "length" : 1.0000000000000009 * millimeter, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 1.757994937260698, "labelDistance" : 4.4825879057515904E-4 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFzgPJAK29af1wAR_1);
                    skSolve(sketch);
                }
            };
        try(features.FzgPJAK29af1wAR_1(id));
        features.FKkQCIhn6jLOJmG_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ymkflhQZDthnjv_query;
                    ymkflhQZDthnjv_query = qSketchRegion(id + "FzgPJAK29af1wAR_1", true);
                    var hgBNZkvMGVJpFf_query;
                    hgBNZkvMGVJpFf_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvC0M5R4R5R6R7R8RaRbRcRdSc$3GHAN43TqQbrR4C6S4$BODYR6R7R8CbA1S11.9$Fw63nOXcWXwYQEG_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FKkQCIhn6jLOJmG_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ymkflhQZDthnjv_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([hgBNZkvMGVJpFf_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FKkQCIhn6jLOJmG_1(id));
        features.Fx4eVj7Ifd5Vf3D_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var bRGSCvdfNhTNBv_query;
                    bRGSCvdfNhTNBv_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcrl8gCnZ8coE4w_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$59hhqXdNeCsLR4C6S4$FACER6R7R8CbA1S11.9$FCtJCeIgBk8BAyl_1opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "Fx4eVj7Ifd5Vf3D_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([bRGSCvdfNhTNBv_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.Fx4eVj7Ifd5Vf3D_1(id));
        features.FH7JpftYGqVHHpc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CNyLLjJQwsYXJy_query;
                    CNyLLjJQwsYXJy_query=qCompressed(1.0,"&250$eJxlUF1zojAU/TPZx3YMCpbHAMGNCugNu9a+MJGkmlqJBaylv36DzHS2u2/Jvefc8/EjcNH6ououcfkOSVXrdyXj2pyIE47sDDtI6kacdnp/Ea02VSRaQXDi/L/Ju7PieIwyYDOWkmUR0RVNI5qGW+4jU+u9rsRrQ/DtsECqanXb9axAIPr14RNEoxm1bg66aU09DB9QCJTkLEvtwpxVfZNkMnAQkwRzjO89FGf+cn7RO6w23dNTV4yuulbZ2aq/9RFvhyTiC5qHPwua5izfcoWao2rLw2CASV4it5HBsiu1u0jewQ2n1lFMQgpTeAA/LAc1H8VXb1xlj+Xm8bpd01kxMmf60dYXqaC08fiGrvKiJ9q8HuC+NHBgDJOhWnDB+37yTqH4c7+ak4Xji2d8JVBgKEGCsqa8JEmOJvj1+QbRdzpg8YWqElLOXxh/HsFvi8CTHsKnSDe8FXWb/yWGbV+L4zpkh8p7WWbz06xX64smq5vtfwzeYXU/tbF3xrwqUZlzMDwsx0cszSlwGuZ/AFniu30=",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "FH7JpftYGqVHHpc_1", { "entities" : qUnion([CNyLLjJQwsYXJy_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FH7JpftYGqVHHpc_1(id));
        features.Fr7O9zk6HPSAT21_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var nEAfBemYQAWUsC_query;
                    nEAfBemYQAWUsC_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FO9LJuib1eWyZZy_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5sdBLyci5KMvC0M5R4R5R6R7R8CbA1S11.-d$FzgPJAK29af1wAR_1RbRcRdSc$6MMMkoBUzqRDC0M5R4R5R6R7R8R11RbRcRdSc$nMAcJjISf0RVR4C6S4$FACER6R7R8CbA1S11.9$FH7JpftYGqVHHpc_1opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "Fr7O9zk6HPSAT21_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([nEAfBemYQAWUsC_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.Fr7O9zk6HPSAT21_1(id));
        return context;
    }, millimeter, {});
