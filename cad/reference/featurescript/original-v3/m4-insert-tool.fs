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
        features.FvINJ5KpgrqkmyG_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFvINJ5KpgrqkmyG_0 = { "5ZYOPf3PaRer" : [0.0, 0.0, 1.0, 0.0, 0.005750000000000001, -1.0] };
                    {
                    }
                    var hJDLncnADweLUD_query;
                    hJDLncnADweLUD_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FvINJ5KpgrqkmyG_0", { "sketchPlane" : qUnion([hJDLncnADweLUD_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "5ZYOPf3PaRer", { "construction" : false, "index" : "0" });
                    {
                        var iOsNssAfoWAciZ_query;
                        iOsNssAfoWAciZ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "5ZYOPf3PaRer.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5ZYOPf3PaRer.center", "externalSecond" : qUnion([iOsNssAfoWAciZ_query]) });
                    }
                    {
                        skConstraint(sketch, "PAlOMCzXWJcT", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "5ZYOPf3PaRer", "length" : { 'value' : try(11.5 * millimeter), 'expression' : "11.5 mm" }.value, "labelRatio" : 2.081887807985329, "labelAngle" : -1.6422968415526438 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFvINJ5KpgrqkmyG_0);
                    skSolve(sketch);
                }
            };
        try(features.FvINJ5KpgrqkmyG_0(id));
        features.F4PKh0mctNVU71s_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var veBWgLgEiUoBje_query;
                    veBWgLgEiUoBje_query = qSketchRegion(id + "FvINJ5KpgrqkmyG_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "F4PKh0mctNVU71s_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([veBWgLgEiUoBje_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(5.5 * millimeter), 'expression' : "5.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F4PKh0mctNVU71s_0(id));
        features.FSYji05nJbYfabi_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFSYji05nJbYfabi_1 = { "kapIyGIHutz0" : [0.0, 0.0, 1.0, 0.0, 0.0022500000000000003, -1.0] };
                    {
                    }
                    var NJUeVjejgoTGup_query;
                    NJUeVjejgoTGup_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FSYji05nJbYfabi_1", { "sketchPlane" : qUnion([NJUeVjejgoTGup_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "kapIyGIHutz0", { "construction" : false, "index" : "0" });
                    {
                        var cgIfyNUEdySgOS_query;
                        cgIfyNUEdySgOS_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "kapIyGIHutz0.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "kapIyGIHutz0.center", "externalSecond" : qUnion([cgIfyNUEdySgOS_query]) });
                    }
                    {
                        skConstraint(sketch, "GKDXRK7FPHzz", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "kapIyGIHutz0", "length" : { 'value' : try(4.5 * millimeter), 'expression' : "4.5 mm" }.value, "labelRatio" : 2.1044813638957405, "labelAngle" : -2.0899830592765043 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFSYji05nJbYfabi_1);
                    skSolve(sketch);
                }
            };
        try(features.FSYji05nJbYfabi_1(id));
        features.FOuChrsAx8Xjjly_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YWmXreVeQwTUnC_query;
                    YWmXreVeQwTUnC_query = qSketchRegion(id + "FSYji05nJbYfabi_1", true);
                    var zEiRsOfpKYbnVg_query;
                    zEiRsOfpKYbnVg_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$BODYR6R7R8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "FOuChrsAx8Xjjly_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([YWmXreVeQwTUnC_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(15 * millimeter), 'expression' : "15 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([zEiRsOfpKYbnVg_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FOuChrsAx8Xjjly_1(id));
        features.FXmZ28ubIFY0KBu_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFXmZ28ubIFY0KBu_1 = { "vhmqdo9oPptv" : [0.0, 0.0, 1.0, 0.0, 0.002875, -1.0] };
                    {
                    }
                    var igJRturzEStxJa_query;
                    igJRturzEStxJa_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "FXmZ28ubIFY0KBu_1", { "sketchPlane" : qUnion([igJRturzEStxJa_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "vhmqdo9oPptv", { "construction" : false, "index" : "0" });
                    {
                        var HECiGWoBaJkkYl_query;
                        HECiGWoBaJkkYl_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "vhmqdo9oPptv.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "vhmqdo9oPptv.center", "externalSecond" : qUnion([HECiGWoBaJkkYl_query]) });
                    }
                    {
                        skConstraint(sketch, "CFqpzagwZgvu", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "vhmqdo9oPptv", "length" : { 'value' : try(5.75 * millimeter), 'expression' : "5.75 mm" }.value, "labelRatio" : 4.473557946681109, "labelAngle" : -1.5572953032183139 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFXmZ28ubIFY0KBu_1);
                    skSolve(sketch);
                }
            };
        try(features.FXmZ28ubIFY0KBu_1(id));
        features.FLYtFEVkvLwY9aQ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var kPThlPgytQbDZN_query;
                    kPThlPgytQbDZN_query = qSketchRegion(id + "FXmZ28ubIFY0KBu_1", true);
                    var yqScKvlDYygrry_query;
                    yqScKvlDYygrry_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$BODYR6R7R8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FLYtFEVkvLwY9aQ_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([kPThlPgytQbDZN_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(12.5 * millimeter), 'expression' : "12.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([yqScKvlDYygrry_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FLYtFEVkvLwY9aQ_1(id));
        features.Fn0Ec8eQuDuB8xl_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wTRiRduPYjoOBH_query;
                    wTRiRduPYjoOBH_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FSYji05nJbYfabi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$kapIyGIHutz0R4R5R6R7S7$isStartFR8CbA1S11.9$FOuChrsAx8Xjjly_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "Fn0Ec8eQuDuB8xl_1", { "entities" : qUnion([wTRiRduPYjoOBH_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fn0Ec8eQuDuB8xl_1(id));
        features.FoedkdDSMYGddrQ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var JskMWSeGAxwLKl_query;
                    JskMWSeGAxwLKl_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FXmZ28ubIFY0KBu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$vhmqdo9oPptvR4R5R6R7S7$isStartFR8CbA1S11.9$FLYtFEVkvLwY9aQ_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "FoedkdDSMYGddrQ_1", { "entities" : qUnion([JskMWSeGAxwLKl_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FoedkdDSMYGddrQ_1(id));
        features.FxsNP6kXl1iL4Tn_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YuFlqAlISyilXh_query;
                    YuFlqAlISyilXh_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4R5R6R7S7$isStartFR8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "FxsNP6kXl1iL4Tn_1", { "entities" : qUnion([YuFlqAlISyilXh_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.8 * millimeter), 'expression' : "1.8 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FxsNP6kXl1iL4Tn_1(id));
        features.FNCUuRhtdmdEOre_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var fWqrKPeKofgXTN_query;
                    fWqrKPeKofgXTN_query=qCompressed(1.0,"&22a$eJxlkFGTmjAUhf/M7ePuEBSRR8BgUxXZhG7LvjCRpJpxMRiCW/99g8y0M9u33Nw553znfkkCeBmkue8CdgAhjbpJkRndxn7q7RYM+SBUz9uDOg7cKn1ZcctjtPP/35T3TjI0gz0la5LH23qFC5yvcJ5WLAJt1FFd+HsfI2ccMA7yYpW9j6qEA/47sDng1Ro7mpPqrTbT5xJSiuOS7HO30J00j0giEh+IiBFD6HkB2Y3k34JNdzTXc3tf196HMnLfufTrWPFhJIBtcJl+rXFekrJiEvqztM1pAiCCNRC8Vfvi16zgVBoapKEjyuIU05AuWQiqZ5Ybm9EobabgCLJ5sTl5bWPz1+8h6mtPd/i3NYOQtBnR46IeHcbiFI3Xoz6d0fl0ChrQxej9z/BJQvazffOXw4FklbdJhhrRhgoqHd3t1F6FjnTR2ZuTovknLQoh21Y2w6/n2/ajivjLKHb3Zj9wUT44PiU+IfEcuhYHrd8lv+gumR5OFQHJS0wZTss/5vKw8g==",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "FNCUuRhtdmdEOre_1", { "entities" : qUnion([fWqrKPeKofgXTN_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(1.8 * millimeter), 'expression' : "1.8 mm" }.value, "width1" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FNCUuRhtdmdEOre_1(id));
        features.FczNLXME7Omz0iX_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var flsnHnrohtKtEb_query;
                    flsnHnrohtKtEb_query=qCompressed(1.0,"&1e1$eJxlkFtzgjAQhf9M+tohykUfuQSbqkAT2ql9YSJEySgXQ2zl3zeA40ynj7s7e75zzpNngbcrl/3WpnuwP/O64EUom8qFvqF3cAYK0bFqL45XpkRTB0wxF25n/y9p33IK5yAmeIUjd5MFKEFRgCJ/R5egkeIoanbuRmGLMsBrJVQ/fHkMoMdATYCCFdJuStGpRk7LBfAJclMcR/rQtFyOSFx4M4ALF1IIn20QfuPo1Vq3R3k5Vf0qM36E5HGr6Zch4ihUALpGqf+SoSjF6Y5y0J24ysvJAC5oDqyvXZwc5gkjXBKL2MQhC+oA0VHFpArJ0s8n4hKEZrIujSpX0ce7A7vMaFp0U/JacJIPnt0ku4e5V4tr1UzVEkjgnFi+owOHro8GCoGmlifQfnyPl7uHP+BbFyX26fMMxcZM6ww2rV+y6qAd57pbb6ObH9G/JQybTw==",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FczNLXME7Omz0iX_1", { "entities" : qUnion([flsnHnrohtKtEb_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.25 * millimeter), 'expression' : "0.25 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FczNLXME7Omz0iX_1(id));
        features.FNz3hQsK13up77D_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var nKsCkClffPpaCc_query;
                    nKsCkClffPpaCc_query=qCompressed(1.0,"&1e1$eJxlkEtvwjAQhP/M9lphyivHPBxqEQLYUdX0EhnsEgsSB8eB8u+bB0KqetxdzXyz8+JNYddIc1/P2B72Z1kKKUKjCxf5o3aHxiBUzYu9OjbcKl0G3HIXrcf/L8m9kgy9wYaSJYndKAvwFscBjv2UOaCNOqqSn+veeMo4yNIqe+9UHgf8HNgEcLDEbZpc1VabYbkAn2I3IZu4PehKmh5JhDcGIlzEEHqdQfhZfI0XzZ6E6WjlNRm6KSM3VUu/dC/2RgLYCif+e4bjhCQpk1CfpD3kQwAi2AGueXER2tHbyl7plM7onC7YHFTNLDc2pI5/GIgOhFFqQ/xxuka31OG7DOkK/1jTCEkPXWZ3mz2eeVRLSquHaimi6I1O/Xn7cOj6uKNQNGntKZo91f3lkeEPWEtxEgFbp0shTA/2c158S9NKOXhR23yP/gVsmJw4",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "FNz3hQsK13up77D_1", { "entities" : qUnion([nKsCkClffPpaCc_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FNz3hQsK13up77D_1(id));
        features.FZm3QXznyg1GAom_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var TzpuEABgSXAMaF_query;
                    TzpuEABgSXAMaF_query=qCompressed(1.0,"&1e1$eJxlkE9zgjAQxb/M9toxKopHCEHTKmrCoZ6YAFGiCDSEqfTTlz9OZzo97u6893v7XlwLjo3U7W7BY4hzWaQy9XV5dxCedDs0hVTV4h6rSyOMKgtPGOGg3fT/JWwrydEM9oyuaeBsI48cSOCRAJ/4CkqtLqoQeT0YW1yALIwyba9yBZDfgc+BeGvSpclUbUo9Lm3AjDgh3QfdoaykHpA0dadAUwdxhF4X4PPTVU2s4i0+nUWsIvSltNxXHf2zf3EwSoG/kxBvIhKENDxxCfVNmiQbA9CUJ3ATFW3XdNOY7wmz2IItmc2XoGpuhDY+W+FkJK7A3zc407XzsD+u17yNUFmRh9FNKlnSZ3YO0fOZZ7W0MOVYLUMMzZiFl93DvoNJT2Fo3tkztPhVD5dnhj/gYkISWx4br3HtR96DcSbuZ6k7qQB32zU/oH8AufucTQ==",id);
                    annotation { "Feature Name" : "Chamfer 7" }
                    chamfer(context, id + "FZm3QXznyg1GAom_1", { "entities" : qUnion([TzpuEABgSXAMaF_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.3 * millimeter), 'expression' : "0.3 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FZm3QXznyg1GAom_1(id));
        features.FCs7Gjnd7ZvjU0e_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFCs7Gjnd7ZvjU0e_1 = { "qZJiF6iMuVr4" : [0.0, 0.0, 1.0, 0.0, 0.0065000000000000014, -1.0] };
                    {
                    }
                    var CWpOODYxVPdElw_query;
                    CWpOODYxVPdElw_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "FCs7Gjnd7ZvjU0e_1", { "sketchPlane" : qUnion([CWpOODYxVPdElw_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "qZJiF6iMuVr4", { "construction" : false, "index" : "0" });
                    {
                        var ynIjsQXLsPCrXp_query;
                        ynIjsQXLsPCrXp_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "qZJiF6iMuVr4.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qZJiF6iMuVr4.center", "externalSecond" : qUnion([ynIjsQXLsPCrXp_query]) });
                    }
                    {
                        skConstraint(sketch, "Z6aphpqW6lyN", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "qZJiF6iMuVr4", "length" : { 'value' : try(13 * millimeter), 'expression' : "13 mm" }.value, "labelRatio" : 1.5906426585841955, "labelAngle" : -0.12174941734977013 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFCs7Gjnd7ZvjU0e_1);
                    skSolve(sketch);
                }
            };
        try(features.FCs7Gjnd7ZvjU0e_1(id));
        features.FcoE5q73qQbZGmV_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vkNbroHyetOwmC_query;
                    vkNbroHyetOwmC_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS8$TOPOLOGYS8$entitiesA1A2C0M5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R5R6R7R8R9CcA1S-d.7$imprintRcS7$IMPRINTD1R5C7S4$FACER7R8R9R12RcR13",id);
                    var dfEcsapBrgJPFR_query;
                    dfEcsapBrgJPFR_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$BODYR6R7R8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FcoE5q73qQbZGmV_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([vkNbroHyetOwmC_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([dfEcsapBrgJPFR_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FcoE5q73qQbZGmV_1(id));
        features.F59jOCSbIfXN1Ei_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var kRLCVJxTJUrEcE_query;
                    kRLCVJxTJUrEcE_query=qCompressed(1.0,"&22a$eJxlUNtyojAYfpnsZTsEQeolxsCmrkiT1B29YSLJatpCIES3vv0GmdnZw91/mO/4ZRmDl4uyt03MjkAqq69KZtY0aYgCf4MhkHoQzVGfLsJp066EEynchP9/+K1TDM7AlpKcFOm3aoVLXKxwgfZsAYzVJ92KjyGFd2IBVOu0u42opQD498IigFc59m7OenDGTscngChOOdkW/mE6Ze+SRC5DQGQKGYSPc5BdSfEcr7uT7d+bW14FP7VV286r92PEO5EEbI05+lrhghO+ZwoM78rV58kAkawG8WG/LX/MSkGVpTFKvKMsRZgm9IkuUD2pLUAWletz0NSu2L0mcKgC0+FPZy9S0drHY99xyasR6PPOKRxLoyGd0WhqgMZ0/jflgwIZGpL8rZXJ4fr2GqgK0ppKqryp/vCss7neXHY28lAYjViWAD0wJ6zjf9BA30RtcNwns/7leMib3cgzVpiWd0P/SD9A+Zj4QEdjPpRoTbecBo9ZAFJwTBlG/BeF5bBd",id);
                    annotation { "Feature Name" : "Chamfer 8" }
                    chamfer(context, id + "F59jOCSbIfXN1Ei_1", { "entities" : qUnion([kRLCVJxTJUrEcE_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F59jOCSbIfXN1Ei_1(id));
        features.FXfuqJI5DwFnuLn_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFXfuqJI5DwFnuLn_1 = { "rSW8wxlCQvtd.0" : [0.005750000000000001, 5.000000000000004E-4, 0.7071067811865469, -0.7071067811865481, 0.0, 7.071067811865475E-4], "fUmFXKa3R9jg.0" : [3.9801020972288987E-19, 0.0, 1.0, 0.0, 0.00625, 0.0065000000000000014], "vkTBz6ysGBxX.0" : [0.005750000000000001, 0.0055, 0.0, -1.0, 0.0018000000000000004, 0.004999999999999999], "onk36NhaK2qR.0" : [0.00395, 0.0055, 0.7071067811865475, -0.7071067811865475, 2.500000000000015E-4, 0.0025455844122715715], "vqkVHUZhv7wU.0" : [0.0037, 0.0055, 0.9238795325112865, -0.38268343236509017, 0.0, 4.61939766255645E-4], "v997ZvVBBHui.0" : [0.0029749999999999998, 0.0055, 0.19611613513818357, -0.9805806756909203, -5.099019513592789E-4, 0.0], "Wnn6Vf63gAjk.0" : [0.002875, 0.0125, 0.0, -1.0, 5.000000000000004E-4, 0.006500000000000001], "w8wcbzjTsV5f.0" : [0.002375, 0.0125, 0.7071067811865472, -0.7071067811865479, 2.000000000000003E-4, 7.071067811865478E-4], "7T6gqoxya3T8.0" : [0.0021750000000000007, 0.0125, 0.9238795325112862, -0.3826834323650909, 8.117941502193096E-5, 3.6955181300451416E-4], "6zZxD6ghL5vI.0" : [0.0022500000000000003, 0.015, 0.0, -1.0, 0.001494461144637001, 0.0025310660171779815], "qnZtFiQvnqX8.0" : [7.500000000000003E-4, 0.015, 0.7071067811865474, -0.7071067811865478, 3.0000000000000035E-4, 0.0021213203435596416], "mpAGDfHGwEug.0" : [4.500000000000017E-4, 0.015, 0.923879532511286, -0.3826834323650919, 0.0, 5.543277195067699E-4], "Sf6tHDPpH46m.0.orphan" : [0.0, 0.016060398891568184], "QqzZViZkCmBA.0.orphan" : [-4.500000000000014E-4, 0.015], "rgaS4FnyAXtF.0.orphan" : [-0.0065000000000000014, 0.0], "7PnLVooesLX5.0.trimOffspring" : [3.520859547548641E-19, 0.0055, 1.0, 0.0, 0.002974999999999999, 0.0036999999999999997], "TvBQYjHryVag.0.orphan" : [-0.0065000000000000014, -0.01], "yoTnMpv660Vl.0" : [0.001206285087556401, 0.016748361559200176, -0.9993192867146183, 0.036891234733829575, 0.0012071067811792238, 7.407846369932801E-4], "yoTnMpv660Vl.1" : [2.7344953779188073E-4, 0.017003605126807427, 0.6453637832106781, -0.7638753742070764, 2.983668741950265E-4, 9.521524542662202E-4], "yoTnMpv660Vl.2" : [9.571067811865468E-4, 0.01620710678118655, 0.7071067811865474, -0.7071067811865478, -9.782473475931214E-5, 0.003032491295330146], "yoTnMpv660Vl.5" : [0.003875, 0.0125, 0.0, -1.0, 3.0067947804323335E-4, 0.005510786437626905], "yoTnMpv660Vl.6" : [0.003530776499594519, 0.007333437062778575, 0.7071067811865488, -0.7071067811865464, 4.868055427609706E-4, 8.597645010149579E-4], "yoTnMpv660Vl.7" : [0.0036892636214397893, 0.007174949940933307, 0.7071067811865476, -0.7071067811865476, 6.356298638399012E-4, 0.0043285348974085635], "yoTnMpv660Vl.8" : [0.006750000000000001, 0.0055, 0.0, -1.0, 0.0013857864376269052, 0.003556548419971682], "yoTnMpv660Vl.9" : [-9.018057602723528E-4, 0.0019434515800283193, 1.0, 0.0, 0.007651805760272353, 0.008563657632900078], "yoTnMpv660Vl.10" : [0.0066580589076936925, -0.010109686836290438, -0.08299332078544071, -0.9965501034594322, -0.012094864447334252, -0.010144684949803917], "1iOXxczZKrTq.0.end.orphan" : [4.500000000000017E-4, 0.015], "qcbcB6eu4l4B" : [-1.242878048437421E-20, 0.016, 1.24287804843742E-17, -1.0, -7.928932188134528E-4, 0.0010000000000000009], "cEv4bFHu693n" : [2.2500000000000086E-4, 0.015, 1.0, 0.0, -2.2500000000000086E-4, 2.2500000000000086E-4], "5iLEEjxMU3y9" : [0.0033656071304874516, 0.01342637773427036, 0.3834087250206756, -0.9235787728060991, -6.890954045699804E-4, 0.0013285896649458905], "hHyIwW3C8gCN" : [0.0, 4.0, 0.003875, 0.006989213562373095, 0.0075000000000000015, 0.0, 1.151650429449605E-4, -0.0024422307092361872, -4.3443693073337217E-4, -0.013783739683391388, 0.00391338834764832, 0.006175136659294367, 0.007644812310244459, 0.004594579894463796, 0.0, 1.0], "NI2PzECMAf7S0" : [0.003913388347648319, 0.005411611652351681], "LNaFACl3F8Ac" : [0.006999775451543027, 0.0, 1.0, 0.0, -4.997754515430252E-4, 5.002245484569748E-4] };
                    {
                    }
                    var NJojasYKjdbcwO_query;
                    NJojasYKjdbcwO_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FXfuqJI5DwFnuLn_1", { "sketchPlane" : qUnion([NJojasYKjdbcwO_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "rSW8wxlCQvtd.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "fUmFXKa3R9jg.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "vkTBz6ysGBxX.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "onk36NhaK2qR.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "vqkVHUZhv7wU.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "v997ZvVBBHui.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "Wnn6Vf63gAjk.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "w8wcbzjTsV5f.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "7T6gqoxya3T8.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "6zZxD6ghL5vI.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "qnZtFiQvnqX8.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "mpAGDfHGwEug.0", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "Sf6tHDPpH46m.0.orphan", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "QqzZViZkCmBA.0.orphan", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "rgaS4FnyAXtF.0.orphan", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "7PnLVooesLX5.0.trimOffspring", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "TvBQYjHryVag.0.orphan", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.1", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.2", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.5", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.6", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.7", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.8", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.9", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "yoTnMpv660Vl.10", { "construction" : true, "index" : "0" });
                    skPoint(sketch, "1iOXxczZKrTq.0.end.orphan", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "qcbcB6eu4l4B", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "cEv4bFHu693n", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "5iLEEjxMU3y9", { "construction" : false, "index" : "0" });
                    skInterpolatedSplineSegment(sketch, "hHyIwW3C8gCN", { "construction" : false, "index" : "0", "geometryIsPeriodic" : false, ".hasHandlesInSketch" : true, ".0.hasInternalHandle" : true, ".1.hasInternalHandle" : true, "splinePointParamCount" : 0.0, "splinePointCount" : 2.0 });
                    skPoint(sketch, "NI2PzECMAf7S0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "LNaFACl3F8Ac", { "construction" : false, "index" : "0" });
                    {
                        var mLgdFCpmeifbXv_query;
                        mLgdFCpmeifbXv_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "TjV78if2Bj4r.startSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "Sf6tHDPpH46m.0.orphan", "externalSecond" : qUnion([mLgdFCpmeifbXv_query]) });
                    }
                    {
                        var DUWoYfHrZtyqjM_query;
                        DUWoYfHrZtyqjM_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4C6S4$FACER6R7R8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbSa$SWEPT_FACE",id);
                        var rZywNqysqPXdCE_query;
                        rZywNqysqPXdCE_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4R5R6R7S7$isStartFR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "kcQ6cJf8vK9g.0.start.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.SILHOUETTE_START, "localFirst" : "TvBQYjHryVag.0.orphan", "externalSecond" : qUnion([qCoEdge(DUWoYfHrZtyqjM_query, rZywNqysqPXdCE_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        var MVDStOKcOTkGsz_query;
                        MVDStOKcOTkGsz_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerC0M5R4R5R6R7R8CbA1S11.-d$FCs7Gjnd7ZvjU0e_1RbRcRdSc$qZJiF6iMuVr4R4C6S4$FACER6R7R8CbA1S11.9$F59jOCSbIfXN1Ei_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "rSW8wxlCQvtd.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "rSW8wxlCQvtd.0", "externalFace" : qUnion([MVDStOKcOTkGsz_query]) });
                    }
                    {
                        var cbODoVofRujdTn_query;
                        cbODoVofRujdTn_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4C6S4$FACER6R7S7$isStartTR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_FACE",id);
                        var NguJOkHUIJzITs_query;
                        NguJOkHUIJzITs_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4R5R6R7S7$isStartTR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "fUmFXKa3R9jg.0.start.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.SILHOUETTE_START, "localFirst" : "rgaS4FnyAXtF.0.orphan", "externalSecond" : qUnion([qCoEdge(cbODoVofRujdTn_query, NguJOkHUIJzITs_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        var qyHLiRFMLqNQie_query;
                        qyHLiRFMLqNQie_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4C6S4$FACER6R7S7$isStartTR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_FACE",id);
                        var DChDcZYnRGJnsb_query;
                        DChDcZYnRGJnsb_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4R5R6R7S7$isStartTR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "fUmFXKa3R9jg.0.end.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.SILHOUETTE_END, "localFirst" : "fUmFXKa3R9jg.0.end", "externalSecond" : qUnion([qCoEdge(qyHLiRFMLqNQie_query, DChDcZYnRGJnsb_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        var lVuypKbfDYbAaR_query;
                        lVuypKbfDYbAaR_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4C6S4$FACER6R7S7$isStartTR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_FACE",id);
                        var nctgcwQpfYwtrj_query;
                        nctgcwQpfYwtrj_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCs7Gjnd7ZvjU0e_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qZJiF6iMuVr4R4R5R6R7S7$isStartTR8CbA1S11.9$FcoE5q73qQbZGmV_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "fUmFXKa3R9jg.0.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.USE, "localFirst" : "fUmFXKa3R9jg.0", "externalSecond" : qUnion([qCoEdge(lVuypKbfDYbAaR_query, nctgcwQpfYwtrj_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        var BbnmGCPafEdIXB_query;
                        BbnmGCPafEdIXB_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$FACER6R7R8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbSa$SWEPT_FACE",id);
                        skConstraint(sketch, "vkTBz6ysGBxX.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "vkTBz6ysGBxX.0", "externalFace" : qUnion([BbnmGCPafEdIXB_query]) });
                    }
                    {
                        var fUAPLqDsFjLVYG_query;
                        fUAPLqDsFjLVYG_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$FACER6R7R8CbA1S11.9$FxsNP6kXl1iL4Tn_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "onk36NhaK2qR.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "onk36NhaK2qR.0", "externalFace" : qUnion([fUAPLqDsFjLVYG_query]) });
                    }
                    {
                        var KFzOyxEthZkZoW_query;
                        KFzOyxEthZkZoW_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$FACER6R7R8CbA1S11.9$FczNLXME7Omz0iX_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "vqkVHUZhv7wU.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "vqkVHUZhv7wU.0", "externalFace" : qUnion([KFzOyxEthZkZoW_query]) });
                    }
                    {
                        var qhDTxeZrluIKBq_query;
                        qhDTxeZrluIKBq_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbS8$CAP_FACE",id);
                        var navDSbYdUrlLvG_query;
                        navDSbYdUrlLvG_query=qCompressed(1.0,"&21b$eJxlkN1u4jAQhV/Ge9lVBkhSLkNwWC/gpOPsCvYmMrELFuSnjmlLn74hoEqrXlnjoznfmfNj5pOns7aXdSB2ZHfStdIqsU0VQeytA/Rur4ARUaaT1c7sz9KZpp5LJyNYj74r+aXVAsYkRbZgPFoVc5pRPqc83oopaazZm1qeusHYF5Lo2hl3uW7NJKFfg5gQOl/QPtXBdK6xt89HEiONcpbyXmhabQckU7MRYSoCAfAzIMkr47/9Zbu3L8fqsii8N2N12vb0l+upg5EiYknz+FdBec7yrdCkO2pXHm4BmBIl8f9t0+x5nEnUFn0MMMRHERLTCSetS3AalzfilCSTbHnwqtLxv39C6Aqvaem7s2elsbxmjrLifsy9Yla75l4xIIzRj8P+4CSK6ZWCMOntEYKv7UG5Z/gP/N7xLDhuTmBWk7wuoGnjg6ye+8Rl3+1s1Tc/oBEkgv5u8QCKJOUHX23WNEyrD89sCsASR/AJ+B2rkg==",id);
                        skConstraint(sketch, "RYe6XSfTo6lY.0.end.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.SILHOUETTE_END, "localFirst" : "7PnLVooesLX5.0.trimOffspring.end", "externalSecond" : qUnion([qCoEdge(qhDTxeZrluIKBq_query, navDSbYdUrlLvG_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        var uEgdcNtsIqjbzL_query;
                        uEgdcNtsIqjbzL_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerC0M5R4R5R6R7R8CbA1S11.-d$FXmZ28ubIFY0KBu_1RbRcRdSc$vhmqdo9oPptvR4C6S4$FACER6R7R8CbA1S11.9$FNCUuRhtdmdEOre_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "v997ZvVBBHui.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "v997ZvVBBHui.0", "externalFace" : qUnion([uEgdcNtsIqjbzL_query]) });
                    }
                    {
                        var sUfFMXrZmqdval_query;
                        sUfFMXrZmqdval_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FXmZ28ubIFY0KBu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$vhmqdo9oPptvR4C6S4$FACER6R7R8CbA1S11.9$FLYtFEVkvLwY9aQ_1opExtrudeRbSa$SWEPT_FACE",id);
                        skConstraint(sketch, "Wnn6Vf63gAjk.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "Wnn6Vf63gAjk.0", "externalFace" : qUnion([sUfFMXrZmqdval_query]) });
                    }
                    {
                        var dHpDJdfXYoTqrY_query;
                        dHpDJdfXYoTqrY_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FXmZ28ubIFY0KBu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$vhmqdo9oPptvR4C6S4$FACER6R7R8CbA1S11.9$FoedkdDSMYGddrQ_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "w8wcbzjTsV5f.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "w8wcbzjTsV5f.0", "externalFace" : qUnion([dHpDJdfXYoTqrY_query]) });
                    }
                    {
                        var NpKSsSraVhlMWa_query;
                        NpKSsSraVhlMWa_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FXmZ28ubIFY0KBu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$vhmqdo9oPptvR4C6S4$FACER6R7R8CbA1S11.9$FNz3hQsK13up77D_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "7T6gqoxya3T8.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "7T6gqoxya3T8.0", "externalFace" : qUnion([NpKSsSraVhlMWa_query]) });
                    }
                    {
                        var SUeitygSeFODYH_query;
                        SUeitygSeFODYH_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FSYji05nJbYfabi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$kapIyGIHutz0R4C6S4$FACER6R7R8CbA1S11.9$FOuChrsAx8Xjjly_1opExtrudeRbSa$SWEPT_FACE",id);
                        skConstraint(sketch, "6zZxD6ghL5vI.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "6zZxD6ghL5vI.0", "externalFace" : qUnion([SUeitygSeFODYH_query]) });
                    }
                    {
                        var lpLLtgaGQISauJ_query;
                        lpLLtgaGQISauJ_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FSYji05nJbYfabi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$kapIyGIHutz0R4C6S4$FACER6R7R8CbA1S11.9$Fn0Ec8eQuDuB8xl_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "qnZtFiQvnqX8.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "qnZtFiQvnqX8.0", "externalFace" : qUnion([lpLLtgaGQISauJ_query]) });
                    }
                    {
                        var XZubYVSUXSFHMY_query;
                        XZubYVSUXSFHMY_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FSYji05nJbYfabi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$kapIyGIHutz0R4C6S4$FACER6R7R8CbA1S11.9$FZm3QXznyg1GAom_1opChamferRbSa$BLEND_FACE",id);
                        skConstraint(sketch, "mpAGDfHGwEug.0.silh", { "constraintType" : ConstraintType.SILHOUETTED, "index" : "0", "name" : "", "silhouetteType" : SketchSilhouetteDisambiguation.ALIGNED, "localCurve" : "mpAGDfHGwEug.0", "externalFace" : qUnion([XZubYVSUXSFHMY_query]) });
                    }
                    {
                        var ViCqTMoEAbTcJx_query;
                        ViCqTMoEAbTcJx_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FSYji05nJbYfabi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$kapIyGIHutz0R4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$FOuChrsAx8Xjjly_1opExtrudeRbS8$CAP_FACE",id);
                        var OFEpuxOnFvBeir_query;
                        OFEpuxOnFvBeir_query=qCompressed(1.0,"&21b$eJxlkM1uozAUhV/GXc6ImxRClsaY1J2GNDaLZjbIYDdxGn7GGE3o0w+QqNKoK+v66p7vnPMQ+WjfaztsA1Gg4qJrpVVimwoD8bYB926vgAVSppNVYY69dKapY+kkhu3i+yYbWi1giXacbViKX/KYvtI0pik5iDVqrDmaWl66WdgXEunaGTdMV5FE9GsQj4jGGzq6OpnONfb2GSLCKc7YLh0XTavtjGQqWiCmMAiAnwFKxOFsPL9+Lg7vsjA5/DVW79qR/meKOgspJH7RjDzlNM1YdhAadR/alaebAaZEiT5ky4YNe+rdp8d9HvAVD8UKmU44aV3C16S8Edco2fXkZDt8Dd/O58uQQ9PSq7O90rycPOPX/B7mXjGrXXOvGDgsuU9WY+AEEzpRODyO8hyCr+t5c/fwH7j2aBnqfR/3UXi9TGByktW7tuOpRNHL2PyM5iA56O8SP0Ch5He13L991sMRNripcuAlX8A/weGs0Q==",id);
                        skConstraint(sketch, "1iOXxczZKrTq.0.start.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.SILHOUETTE_START, "localFirst" : "QqzZViZkCmBA.0.orphan", "externalSecond" : qUnion([qCoEdge(ViCqTMoEAbTcJx_query, OFEpuxOnFvBeir_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        var bsDQzwlBCUBivJ_query;
                        bsDQzwlBCUBivJ_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FSYji05nJbYfabi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$kapIyGIHutz0R4C6S4$FACER6R7S7$isStartFR8CbA1S11.9$FOuChrsAx8Xjjly_1opExtrudeRbS8$CAP_FACE",id);
                        var vruWZjUyZvIarS_query;
                        vruWZjUyZvIarS_query=qCompressed(1.0,"&21b$eJxlkM1uozAUhV/GXc6ImxRClsaY1J2GNDaLZjbIYDdxGn7GGE3o0w+QqNKoK+v66p7vnPMQ+WjfaztsA1Gg4qJrpVVimwoD8bYB926vgAVSppNVYY69dKapY+kkhu3i+yYbWi1giXacbViKX/KYvtI0pik5iDVqrDmaWl66WdgXEunaGTdMV5FE9GsQj4jGGzq6OpnONfb2GSLCKc7YLh0XTavtjGQqWiCmMAiAnwFKxOFsPL9+Lg7vsjA5/DVW79qR/meKOgspJH7RjDzlNM1YdhAadR/alaebAaZEiT5ky4YNe+rdp8d9HvAVD8UKmU44aV3C16S8Edco2fXkZDt8Dd/O58uQQ9PSq7O90rycPOPX/B7mXjGrXXOvGDgsuU9WY+AEEzpRODyO8hyCr+t5c/fwH7j2aBnqfR/3UXi9TGByktW7tuOpRNHL2PyM5iA56O8SP0Ch5He13L991sMRNripcuAlX8A/weGs0Q==",id);
                        skConstraint(sketch, "1iOXxczZKrTq.0.end.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "0", "name" : "", "projectionType" : SketchProjectionType.SILHOUETTE_END, "localFirst" : "1iOXxczZKrTq.0.end.orphan", "externalSecond" : qUnion([qCoEdge(bsDQzwlBCUBivJ_query, vruWZjUyZvIarS_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    {
                        skConstraint(sketch, "rgaS4FnyAXtF.0.orphanCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "fUmFXKa3R9jg.0", "localSecond" : "rgaS4FnyAXtF.0.orphan", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "7PnLVooesLX5.0.coinc2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "7PnLVooesLX5.0.trimOffspring.start", "localSecond" : "v997ZvVBBHui.0.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "jviAmsMPtJdV.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "rSW8wxlCQvtd.0.end", "localSecond" : "fUmFXKa3R9jg.0.start", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.9.start", "localSecond" : "yoTnMpv660Vl.8.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.2.start", "localSecond" : "yoTnMpv660Vl.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.10.start", "localSecond" : "yoTnMpv660Vl.9.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi5", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.1.start", "localSecond" : "yoTnMpv660Vl.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi7", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.6.start", "localSecond" : "yoTnMpv660Vl.5.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi8", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.7.start", "localSecond" : "yoTnMpv660Vl.6.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "yoTnMpv660Vl.coi9", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.8.start", "localSecond" : "yoTnMpv660Vl.7.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "qcbcB6eu4l4B.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qcbcB6eu4l4B.start", "localSecond" : "yoTnMpv660Vl.0.start" });
                    }
                    {
                        skConstraint(sketch, "cEv4bFHu693n.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "cEv4bFHu693n.start", "localSecond" : "qcbcB6eu4l4B.end" });
                    }
                    {
                        skConstraint(sketch, "cEv4bFHu693n.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "cEv4bFHu693n.end", "localSecond" : "mpAGDfHGwEug.0.start" });
                    }
                    {
                        skConstraint(sketch, "IYnowFoUTtWd", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.5", "localSecond" : "Wnn6Vf63gAjk.0", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : -2.1739325837009877, "labelDistance" : 9.883777053263428E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "OujDoWbkgzLW", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "qnZtFiQvnqX8.0", "localSecond" : "yoTnMpv660Vl.2", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -2.453595120673239, "labelDistance" : 0.007947718324008311 * meter });
                    }
                    {
                        skConstraint(sketch, "5iLEEjxMU3y9.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5iLEEjxMU3y9.start", "localSecond" : "yoTnMpv660Vl.2.end" });
                    }
                    {
                        skConstraint(sketch, "5iLEEjxMU3y9.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5iLEEjxMU3y9.end", "localSecond" : "yoTnMpv660Vl.5.start" });
                    }
                    {
                        skConstraint(sketch, "syOGaNe3l698", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "6zZxD6ghL5vI.0.start", "localSecond" : "5iLEEjxMU3y9", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.6970262505239291, "labelDistance" : 0.001508049863108108 * meter });
                    }
                    {
                        skConstraint(sketch, "NBIm1kn5pMsk", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "Wnn6Vf63gAjk.0.start", "localSecond" : "5iLEEjxMU3y9", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -2.3383102731850003, "labelDistance" : -0.0014779637849210337 * meter });
                    }
                    {
                        skConstraint(sketch, "QCcG48xRJNTF", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "onk36NhaK2qR.0", "localSecond" : "yoTnMpv660Vl.5.end", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "labelRatio" : -0.21943914632685718, "labelDistance" : 0.005673384553157924 * meter });
                    }
                    {
                        skConstraint(sketch, "k7lQlNcNSYYY", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "vkTBz6ysGBxX.0", "localSecond" : "yoTnMpv660Vl.8", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.8504109047353257, "labelDistance" : 0.005301373703032733 * meter });
                    }
                    {
                        skConstraint(sketch, "kto2k9ZuwrZI", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "yoTnMpv660Vl.7", "localSecond" : "onk36NhaK2qR.0" });
                    }
                    {
                        skConstraint(sketch, "gO43V5w79Nd6", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "onk36NhaK2qR.0", "localSecond" : "yoTnMpv660Vl.7", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.7257725574378132, "labelDistance" : 1.3059397734710302E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "hHyIwW3C8gCN.0.internal.snap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "hHyIwW3C8gCN.0.internal", "localSecond" : "yoTnMpv660Vl.5.end" });
                    }
                    {
                        skConstraint(sketch, "hHyIwW3C8gCN.1.internal.snap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "hHyIwW3C8gCN.1.internal", "localSecond" : "yoTnMpv660Vl.10.end" });
                    }
                    {
                        skConstraint(sketch, "hHyIwW3C8gCN.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "hHyIwW3C8gCN.start", "localSecond" : "hHyIwW3C8gCN.0.internal" });
                    }
                    {
                        skConstraint(sketch, "hHyIwW3C8gCN.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "hHyIwW3C8gCN.end", "localSecond" : "hHyIwW3C8gCN.1.internal" });
                    }
                    {
                        skConstraint(sketch, "NI2PzECMAf7S0.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "NI2PzECMAf7S0", "localEntity2" : "vqkVHUZhv7wU.0" });
                    }
                    {
                        skConstraint(sketch, "NI2PzECMAf7S1", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "hHyIwW3C8gCN.startHandle.end", "localSecond" : "NI2PzECMAf7S0" });
                    }
                    {
                        skConstraint(sketch, "LNaFACl3F8Ac.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "LNaFACl3F8Ac.start", "localSecond" : "fUmFXKa3R9jg.0.end" });
                    }
                    {
                        skConstraint(sketch, "LNaFACl3F8Ac.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "LNaFACl3F8Ac.end", "localSecond" : "yoTnMpv660Vl.10.end" });
                    }
                    {
                        skConstraint(sketch, "ybDoOE4w4aFN", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "LNaFACl3F8Ac" });
                    }
                    {
                        skConstraint(sketch, "qnXt15Mbcl4o", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "LNaFACl3F8Ac", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 3.1412073922085866, "labelDistance" : 2.1732859022449702E-4 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFXfuqJI5DwFnuLn_1);
                    skSolve(sketch);
                }
            };
        try(features.FXfuqJI5DwFnuLn_1(id));
        features.F2EVainrkwkcaZl_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF2EVainrkwkcaZl_1 = { "plNUSWl9eQYh" : [0.0, 0.003885823767632246, 0.0, -1.0, -0.01743453787639737, 0.01743453787639737] };
                    {
                    }
                    var lSCsIOMoPiufhx_query;
                    lSCsIOMoPiufhx_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "F2EVainrkwkcaZl_1", { "sketchPlane" : qUnion([lSCsIOMoPiufhx_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "plNUSWl9eQYh", { "construction" : false, "index" : "0" });
                    {
                        var BvEAeTyNBETcxQ_query;
                        BvEAeTyNBETcxQ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "plNUSWl9eQYh.startSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "plNUSWl9eQYh.start", "externalSecond" : qUnion([BvEAeTyNBETcxQ_query]) });
                    }
                    {
                        skConstraint(sketch, "plNUSWl9eQYh.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "plNUSWl9eQYh" });
                    }
                    skSetInitialGuess(sketch, initialGuessF2EVainrkwkcaZl_1);
                    skSolve(sketch);
                }
            };
        try(features.F2EVainrkwkcaZl_1(id));
        features.FQdNN5MIyUdsXFG_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var AlpIKzReraEhKx_query;
                    AlpIKzReraEhKx_query = qSketchRegion(id + "FXfuqJI5DwFnuLn_1", true);
                    var GjRanhsqrrdzle_query;
                    GjRanhsqrrdzle_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F2EVainrkwkcaZl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$plNUSWl9eQYh",id);
                    var mClNfbohEXUqyz_query;
                    mClNfbohEXUqyz_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FvINJ5KpgrqkmyG_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5ZYOPf3PaRerR4C6S4$BODYR6R7R8CbA1S11.9$F4PKh0mctNVU71s_0opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Revolve 1" }
                    revolve(context, id + "FQdNN5MIyUdsXFG_1", { "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "entities" : qUnion([AlpIKzReraEhKx_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "axis" : qUnion([GjRanhsqrrdzle_query]), "oppositeDirection" : false, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "angleBack" : { 'value' : try(330 * degree), 'expression' : "330 deg" }.value, "defaultScope" : false, "booleanScope" : qUnion([mClNfbohEXUqyz_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "endBound" : RevolveBoundingType.BLIND, "startBound" : RevolveBoundingType.BLIND, "fullRevolve" : true, "symmetric" : false, "hasStartBound" : false });
                }
            };
        try(features.FQdNN5MIyUdsXFG_1(id));
        features.FumwlL65kSH5kpb_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFumwlL65kSH5kpb_1 = { "TVwadlHvteIp.bottom" : [-0.001528558970663849, 0.036, -1.0, -1.2246467991473532E-16, -0.01152855897066385, 0.008471441029336158], "TVwadlHvteIp.top" : [-0.0016932105645537376, 0.016, -1.0, -1.2246467991473532E-16, -0.01169321056455374, 0.008306789435446268], "TVwadlHvteIp.left" : [0.009999999999999997, 0.01822258429642841, 6.123233995736757E-17, -1.0, -0.017777415703571588, 0.002222584296428406], "TVwadlHvteIp.right" : [-0.010000000000000005, 0.01822258429642842, 6.123233995736762E-17, -1.0, -0.017777415703571577, 0.0022225842964284197], "5jOrvpqZOZDg" : [0.0, 0.008, 1.249000902703301E-16, -1.0, -0.008, 0.008] };
                    {
                    }
                    var bgvnItgmwUbthT_query;
                    bgvnItgmwUbthT_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "FumwlL65kSH5kpb_1", { "sketchPlane" : qUnion([bgvnItgmwUbthT_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "TVwadlHvteIp.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "TVwadlHvteIp.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "TVwadlHvteIp.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "TVwadlHvteIp.right", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "5jOrvpqZOZDg", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "TVwadlHvteIp.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.top", "localSecond" : "TVwadlHvteIp.left" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.bottom", "localSecond" : "TVwadlHvteIp.top" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.left", "localSecond" : "TVwadlHvteIp.right" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.top" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.bottom.start", "localSecond" : "TVwadlHvteIp.left.start" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.bottom.end", "localSecond" : "TVwadlHvteIp.right.start" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.top.start", "localSecond" : "TVwadlHvteIp.left.end" });
                    }
                    {
                        skConstraint(sketch, "TVwadlHvteIp.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.top.end", "localSecond" : "TVwadlHvteIp.right.end" });
                    }
                    {
                        var LdWycTQbCQOuja_query;
                        LdWycTQbCQOuja_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "HOrZaqSAkXJE", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([LdWycTQbCQOuja_query]), "localSecond" : "TVwadlHvteIp.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(16 * millimeter), 'expression' : "16 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.5828034593349223, "labelDistance" : -0.016964247450232506 * meter });
                    }
                    {
                        skConstraint(sketch, "5jOrvpqZOZDg.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "5jOrvpqZOZDg.start", "localEntity2" : "TVwadlHvteIp.top" });
                    }
                    {
                        var KMQRPvgrhbbYWu_query;
                        KMQRPvgrhbbYWu_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "5jOrvpqZOZDg.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5jOrvpqZOZDg.end", "externalSecond" : qUnion([KMQRPvgrhbbYWu_query]) });
                    }
                    {
                        skConstraint(sketch, "B8gWofXGmBd1", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "5jOrvpqZOZDg" });
                    }
                    {
                        skConstraint(sketch, "rA6oZQcTfIr9", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5552006353060625, "labelDistance" : 0.004692426140830399 * meter });
                    }
                    {
                        skConstraint(sketch, "rluyCRGDg2BH", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "TVwadlHvteIp.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4502284660390055, "labelDistance" : -0.007918418683487279 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFumwlL65kSH5kpb_1);
                    skSolve(sketch);
                }
            };
        try(features.FumwlL65kSH5kpb_1(id));
        features.F7QdDcoRcNgb9Pd_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var aPoZopgViElBrv_query;
                    aPoZopgViElBrv_query = qSketchRegion(id + "FumwlL65kSH5kpb_1", true);
                    var vZwfpLRGsThPrx_query;
                    vZwfpLRGsThPrx_query=qCompressed(1.0,"&214$eJx9kdtygjAQhl8mvaxjEChccggaD6AJjnjFBBKVFgE5KX36gsz0pmMvd/f7d//dfTMVsGtE2W0UCiXAk4pdo+TcsDrJM5vVzIAb6W/F7wpB4Qx4BM+xa6xDG22RayPXOlId5GVyTjKWVoZqTfvGDIisTupuUJkMoN+AygDZc0QjcEmqOi/HpAYsggwfe25fyAtRPkdibkoAcwNSCCcqcIJTc1tixb47WbPOQnhPSuEV/fTbsM6zEQd0hXxrESLXx/6RClB9iTq+jAYwp/EEguu6WUqP5pSnqTMd7BKZKEQlH0QjjEQkJgP33i9b0oN2f6TWrq35v+Bpf3WCFZsR/fP8CgS3OIpNVTRyKpsvIUoq7YC/t5Uc1C+hGLVy5CwaVZ9lRLbU/qqmZx9HzorGi+nA2XHXVTa42/MqcOYhzAsi2jxtBYn6F9ED2vrhIPwBOvGq/Q==",id);
                    annotation { "Feature Name" : "Extrude 5" }
                    extrude(context, id + "F7QdDcoRcNgb9Pd_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([aPoZopgViElBrv_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : true, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([vZwfpLRGsThPrx_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F7QdDcoRcNgb9Pd_1(id));
        features.FvoZMycgYTa7t8K_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFvoZMycgYTa7t8K_1 = { "JUrCO4dNEyl1.bottom" : [0.0, 0.0, 1.0, 0.0, -0.01, 0.01], "JUrCO4dNEyl1.top" : [-1.8474593168559399E-34, -0.020000000000000004, 1.0, 0.0, -0.009999999999999998, 0.009999999999999998], "JUrCO4dNEyl1.left" : [-0.01, -0.016266375385785813, -3.6739403974420594E-16, -1.0, -0.01626637538578581, 0.0037336246142141913], "JUrCO4dNEyl1.right" : [0.009999999999999997, -0.013808762109018852, -3.6739403974420594E-16, -1.0, -0.013808762109018848, 0.006191237890981149] };
                    {
                    }
                    var aPwOykIgtpneWS_query;
                    aPwOykIgtpneWS_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "FvoZMycgYTa7t8K_1", { "sketchPlane" : qUnion([aPwOykIgtpneWS_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "JUrCO4dNEyl1.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "JUrCO4dNEyl1.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "JUrCO4dNEyl1.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "JUrCO4dNEyl1.right", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.top", "localSecond" : "JUrCO4dNEyl1.left" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.bottom", "localSecond" : "JUrCO4dNEyl1.top" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.left", "localSecond" : "JUrCO4dNEyl1.right" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.top" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.bottom.start", "localSecond" : "JUrCO4dNEyl1.left.start" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.bottom.end", "localSecond" : "JUrCO4dNEyl1.right.start" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.top.start", "localSecond" : "JUrCO4dNEyl1.left.end" });
                    }
                    {
                        skConstraint(sketch, "JUrCO4dNEyl1.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.top.end", "localSecond" : "JUrCO4dNEyl1.right.end" });
                    }
                    {
                        var mkbYNTtXjAVjyX_query;
                        mkbYNTtXjAVjyX_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "JXbHTIKgr6xP", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "externalEntity1" : qUnion([mkbYNTtXjAVjyX_query]), "localEntity2" : "JUrCO4dNEyl1.bottom" });
                    }
                    {
                        skConstraint(sketch, "YVS7C6zx4NTo", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6413806721536391, "labelDistance" : -0.006295708008110523 * meter });
                    }
                    {
                        skConstraint(sketch, "2oOCpnmFimYE", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "JUrCO4dNEyl1.right", "localSecond" : "JUrCO4dNEyl1.top" });
                    }
                    skSetInitialGuess(sketch, initialGuessFvoZMycgYTa7t8K_1);
                    skSolve(sketch);
                }
            };
        try(features.FvoZMycgYTa7t8K_1(id));
        features.FHgLKDMPjKKJXWF_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wKwvpSslTdXSPp_query;
                    wKwvpSslTdXSPp_query = qSketchRegion(id + "FvoZMycgYTa7t8K_1", true);
                    var PhABraJtDMWLgI_query;
                    PhABraJtDMWLgI_query=qCompressed(1.0,"&214$eJx9kdtygjAQhl8mvaxjEChccggaD6AJjnjFBBKVFgE5KX36gsz0pmMvd/f7d//dfTMVsGtE2W0UCiXAk4pdo+TcsDrJM5vVzIAb6W/F7wpB4Qx4BM+xa6xDG22RayPXOlId5GVyTjKWVoZqTfvGDIisTupuUJkMoN+AygDZc0QjcEmqOi/HpAYsggwfe25fyAtRPkdibkoAcwNSCCcqcIJTc1tixb47WbPOQnhPSuEV/fTbsM6zEQd0hXxrESLXx/6RClB9iTq+jAYwp/EEguu6WUqP5pSnqTMd7BKZKEQlH0QjjEQkJgP33i9b0oN2f6TWrq35v+Bpf3WCFZsR/fP8CgS3OIpNVTRyKpsvIUoq7YC/t5Uc1C+hGLVy5CwaVZ9lRLbU/qqmZx9HzorGi+nA2XHXVTa42/MqcOYhzAsi2jxtBYn6F9ED2vrhIPwBOvGq/Q==",id);
                    annotation { "Feature Name" : "Extrude 6" }
                    extrude(context, id + "FHgLKDMPjKKJXWF_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([wKwvpSslTdXSPp_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : true, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([PhABraJtDMWLgI_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FHgLKDMPjKKJXWF_1(id));
        return context;
    }, millimeter, {});
