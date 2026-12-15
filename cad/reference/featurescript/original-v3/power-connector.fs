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
        features.FuaYL7vJE60OfjR_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFuaYL7vJE60OfjR_0 = { "P6wXNmb7Uh53.bottom" : [3.807531177504541E-5, -0.0027499999999999994, -1.0, -1.2246467991473532E-16, -0.0034619246882249552, 0.003538075311775045], "P6wXNmb7Uh53.top" : [0.0, 0.00275, -1.0, 0.0, -0.0034999999999999996, 0.003500000000000001], "P6wXNmb7Uh53.left" : [0.0035, 8.6697012956496E-19, -1.8369701987210297E-16, 1.0, -0.00275, 0.0027500000000000003], "P6wXNmb7Uh53.right" : [-0.0035000000000000005, 9.717370161812671E-21, -1.8369701987210297E-16, 1.0, -0.00275, 0.0027500000000000007], "P6wXNmb7Uh53.middle" : [0.0, 0.0] };
                    {
                    }
                    var oEZFUfmfmCoOOP_query;
                    oEZFUfmfmCoOOP_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FuaYL7vJE60OfjR_0", { "sketchPlane" : qUnion([oEZFUfmfmCoOOP_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "P6wXNmb7Uh53.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "P6wXNmb7Uh53.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "P6wXNmb7Uh53.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "P6wXNmb7Uh53.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "P6wXNmb7Uh53.middle", { "construction" : true, "index" : "1" });
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "P6wXNmb7Uh53.middle", "localEntity1" : "P6wXNmb7Uh53.top.start", "localEntity2" : "P6wXNmb7Uh53.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "P6wXNmb7Uh53.middle", "localEntity1" : "P6wXNmb7Uh53.top.end", "localEntity2" : "P6wXNmb7Uh53.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "P6wXNmb7Uh53.top", "localSecond" : "P6wXNmb7Uh53.left" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "P6wXNmb7Uh53.bottom", "localSecond" : "P6wXNmb7Uh53.top" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "P6wXNmb7Uh53.left", "localSecond" : "P6wXNmb7Uh53.right" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "P6wXNmb7Uh53.top" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "P6wXNmb7Uh53.bottom.start", "localSecond" : "P6wXNmb7Uh53.left.start" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "P6wXNmb7Uh53.bottom.end", "localSecond" : "P6wXNmb7Uh53.right.start" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "P6wXNmb7Uh53.top.start", "localSecond" : "P6wXNmb7Uh53.left.end" });
                    }
                    {
                        skConstraint(sketch, "P6wXNmb7Uh53.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "P6wXNmb7Uh53.top.end", "localSecond" : "P6wXNmb7Uh53.right.end" });
                    }
                    {
                        var OWTIZyRECLMBYA_query;
                        OWTIZyRECLMBYA_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "P6wXNmb7Uh53.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "P6wXNmb7Uh53.middle", "externalSecond" : qUnion([OWTIZyRECLMBYA_query]) });
                    }
                    {
                        skConstraint(sketch, "CwrMhZxWLT8v", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "P6wXNmb7Uh53.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5.5 * millimeter), 'expression' : "5.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.45443015518775964, "labelDistance" : -0.033251769681479804 * meter });
                    }
                    {
                        skConstraint(sketch, "AtywvPW069c6", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "P6wXNmb7Uh53.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.15813042169655459, "labelDistance" : 0.010345278246343976 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFuaYL7vJE60OfjR_0);
                    skSolve(sketch);
                }
            };
        try(features.FuaYL7vJE60OfjR_0(id));
        features.FlgceHiIPHprmvH_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wffihcZaaTbaFE_query;
                    wffihcZaaTbaFE_query = qSketchRegion(id + "FuaYL7vJE60OfjR_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "FlgceHiIPHprmvH_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([wffihcZaaTbaFE_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : false, "secondDirectionDepth" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FlgceHiIPHprmvH_0(id));
        features.F4LBzvsIjMT1YeA_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF4LBzvsIjMT1YeA_1 = { "fUWDhg2MkYvk.bottom" : [8.492831715149366E-5, -0.0022499999999999994, -1.0, -1.2246467991473532E-16, -0.002915071682848507, 0.0030849283171514937], "fUWDhg2MkYvk.top" : [0.0, 0.0022500000000000007, -1.0, 0.0, -0.0029999999999999996, 0.003000000000000001], "fUWDhg2MkYvk.left" : [0.003, 1.678837365902466E-18, -1.8369701987210297E-16, 1.0, -0.0022500000000000007, 0.0022500000000000003], "fUWDhg2MkYvk.right" : [-0.0030000000000000005, 9.440492864140541E-19, -1.8369701987210297E-16, 1.0, -0.0022500000000000007, 0.0022500000000000003], "fUWDhg2MkYvk.middle" : [0.0, 0.0] };
                    {
                    }
                    var zrrXmukCaRobGg_query;
                    zrrXmukCaRobGg_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "F4LBzvsIjMT1YeA_1", { "sketchPlane" : qUnion([zrrXmukCaRobGg_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "fUWDhg2MkYvk.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "fUWDhg2MkYvk.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "fUWDhg2MkYvk.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "fUWDhg2MkYvk.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "fUWDhg2MkYvk.middle", { "construction" : true, "index" : "1" });
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "fUWDhg2MkYvk.middle", "localEntity1" : "fUWDhg2MkYvk.top.start", "localEntity2" : "fUWDhg2MkYvk.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "fUWDhg2MkYvk.middle", "localEntity1" : "fUWDhg2MkYvk.top.end", "localEntity2" : "fUWDhg2MkYvk.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "fUWDhg2MkYvk.top", "localSecond" : "fUWDhg2MkYvk.left" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "fUWDhg2MkYvk.bottom", "localSecond" : "fUWDhg2MkYvk.top" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "fUWDhg2MkYvk.left", "localSecond" : "fUWDhg2MkYvk.right" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "fUWDhg2MkYvk.top" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "fUWDhg2MkYvk.bottom.start", "localSecond" : "fUWDhg2MkYvk.left.start" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "fUWDhg2MkYvk.bottom.end", "localSecond" : "fUWDhg2MkYvk.right.start" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "fUWDhg2MkYvk.top.start", "localSecond" : "fUWDhg2MkYvk.left.end" });
                    }
                    {
                        skConstraint(sketch, "fUWDhg2MkYvk.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "fUWDhg2MkYvk.top.end", "localSecond" : "fUWDhg2MkYvk.right.end" });
                    }
                    {
                        var qBeXBgBXluAtnX_query;
                        qBeXBgBXluAtnX_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "fUWDhg2MkYvk.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "fUWDhg2MkYvk.middle", "externalSecond" : qUnion([qBeXBgBXluAtnX_query]) });
                    }
                    {
                        skConstraint(sketch, "k164yBWDXhwS", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "fUWDhg2MkYvk.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.5 * millimeter), 'expression' : "4.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4999709057959124, "labelDistance" : -0.004818672884100289 * meter });
                    }
                    {
                        skConstraint(sketch, "G8ceiT7IN3Um", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "fUWDhg2MkYvk.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.9140782286618792, "labelDistance" : 0.013321220630966331 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessF4LBzvsIjMT1YeA_1);
                    skSolve(sketch);
                }
            };
        try(features.F4LBzvsIjMT1YeA_1(id));
        features.FJXZUq0ts6ndsWc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var esEiDTSqGyXeZU_query;
                    esEiDTSqGyXeZU_query = qSketchRegion(id + "F4LBzvsIjMT1YeA_1", true);
                    var YGJuPkIPnDkFYP_query;
                    YGJuPkIPnDkFYP_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1AQD3yiJJWgSZ0Wk5MgChpxVAIWv+9IDO9dMbj7rf7vZ5cC9563l53FtUNKEXH6lwceqaEPPlMMUffGf+R5Npwqs8hIniDQ2eb+ShGoY9CL6UrkK04iBM7do7paQMxA35SQl3HL5cB+huoCcjfIJpDJTol22m5BI8gJ8FROACy4e1dEpeuAbh0dKrrMxvWPUu3i/MLsrVo/0Uy7SJaHjWD+s8Y505UAn1FiRdkKExwklIO3TdXRTUZwCUtBqLYvnyGdb54r6x5LpWS9eiZmMQiNlmQJWEkJwUp6bNuzOagZPMAN+HI9+rBgQVDN5UipmcP4d3IT6cjL5+CrWB9PBQ8EDgOmrY+B5kmG/Sr2r7kJB+apB8oTrLx8Qag5I7v",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "FJXZUq0ts6ndsWc_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([esEiDTSqGyXeZU_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(13.5 * millimeter), 'expression' : "13.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([YGJuPkIPnDkFYP_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FJXZUq0ts6ndsWc_1(id));
        features.FUXv5638rfeSHcC_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var bObPmHIHDBUmHX_query;
                    bObPmHIHDBUmHX_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuaYL7vJE60OfjR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$P6wXNmb7Uh53topC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FlgceHiIPHprmvH_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var nMyLoXLXipFsRo_query;
                    nMyLoXLXipFsRo_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuaYL7vJE60OfjR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$P6wXNmb7Uh53bottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FlgceHiIPHprmvH_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var MXTyPUguMZVHFa_query;
                    MXTyPUguMZVHFa_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuaYL7vJE60OfjR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$P6wXNmb7Uh53bottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FlgceHiIPHprmvH_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var KxyxqyjsEtjqBH_query;
                    KxyxqyjsEtjqBH_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuaYL7vJE60OfjR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$P6wXNmb7Uh53topC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FlgceHiIPHprmvH_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var zxmcsJTgqJCXpE_query;
                    zxmcsJTgqJCXpE_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F4LBzvsIjMT1YeA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$fUWDhg2MkYvktopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FJXZUq0ts6ndsWc_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var DcpkTKLqCwsWYn_query;
                    DcpkTKLqCwsWYn_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F4LBzvsIjMT1YeA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$fUWDhg2MkYvkbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FJXZUq0ts6ndsWc_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var eciIipttkdgNyz_query;
                    eciIipttkdgNyz_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F4LBzvsIjMT1YeA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$fUWDhg2MkYvktopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FJXZUq0ts6ndsWc_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var zCuXovPpLQmTTf_query;
                    zCuXovPpLQmTTf_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F4LBzvsIjMT1YeA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$fUWDhg2MkYvkbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FJXZUq0ts6ndsWc_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FUXv5638rfeSHcC_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([bObPmHIHDBUmHX_query, nMyLoXLXipFsRo_query, MXTyPUguMZVHFa_query, KxyxqyjsEtjqBH_query, zxmcsJTgqJCXpE_query, DcpkTKLqCwsWYn_query, eciIipttkdgNyz_query, zCuXovPpLQmTTf_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FUXv5638rfeSHcC_1(id));
        features.FPJOYSf2OGw2fCv_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WFtzNVCGXPHRLq_query;
                    WFtzNVCGXPHRLq_query=qCompressed(1.0,"&299$eJx9UUtz2jAQ/jPbI4xlYzsc/ZCDUjBUMkPoxSNbAhQecmxBSn99ZWgy03QmN612v9fut9iHH2fZXmc+q0DIVl2kyFp9jNzEmQUMuSBUx4+V2p65UfqUcsMjNHP/7xTXRjLkwZySR5JH0zLFC5ynOE/WbAy6VVt14ocuGllin3GQJ6PMtUfFHPBHwUaA00ds3exUZ3R7/3yAhOKoIPPcNnQj25skEbELRESIITQMIDvz9TS8POHAmW9eaOm8qVbOG6v+2ke8EQlg33GRTEqcF6RYMwndXpp6dzdABKst0SJ4e86PVbjc+V6ljdHH3jP1aUBD+kDHtKI1FVSyAfKGHhjdfNEfwUFuzBcDPtjd7Az1k9CGz6IE90MsBNUxw1uT0XFS3zOOITtsazlRZDFp2uNlUjq6wb9MexaS1v2WokXZM9zkUH8o6lKPjiL0r4F3woGEbDSNf1868jIr0FpGJfprrR4OUACb5Srdbd3Zfn3ZWzjin/BoA9nT88/lq2O64CS6Vd0T2POyFV4UNy+fVAduMAxtkkrrg+Qn3cT3h0WNgeQFpgwnxR+9itFY",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FPJOYSf2OGw2fCv_1", { "entities" : qUnion([WFtzNVCGXPHRLq_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FPJOYSf2OGw2fCv_1(id));
        return context;
    }, millimeter, {});
