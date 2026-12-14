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
        features.FLm4ELUO74RPfeR_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFLm4ELUO74RPfeR_0 = { "zKU5HUVsU9W1.bottom" : [0.002637431712480153, -0.003000000000000002, -1.0, -1.2246467991473532E-16, -0.001362568287519848, 0.006637431712480152], "zKU5HUVsU9W1.top" : [0.0, 0.003, -1.0, 0.0, -0.004000000000000001, 0.003999999999999999], "zKU5HUVsU9W1.left" : [0.004000000000000001, -2.957703212323029E-18, 6.123233995736765E-17, 1.0, -0.0029999999999999983, 0.003000000000000002], "zKU5HUVsU9W1.right" : [-0.003999999999999999, -2.4678444926640877E-18, 6.123233995736765E-17, 1.0, -0.003, 0.003], "zKU5HUVsU9W1.middle" : [0.0, 0.0] };
                    {
                    }
                    var IpLzvEfAnmqhhz_query;
                    IpLzvEfAnmqhhz_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FLm4ELUO74RPfeR_0", { "sketchPlane" : qUnion([IpLzvEfAnmqhhz_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "zKU5HUVsU9W1.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "zKU5HUVsU9W1.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "zKU5HUVsU9W1.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "zKU5HUVsU9W1.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "zKU5HUVsU9W1.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "zKU5HUVsU9W1.middle", "localEntity1" : "zKU5HUVsU9W1.top.start", "localEntity2" : "zKU5HUVsU9W1.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "zKU5HUVsU9W1.middle", "localEntity1" : "zKU5HUVsU9W1.top.end", "localEntity2" : "zKU5HUVsU9W1.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.top", "localSecond" : "zKU5HUVsU9W1.left" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.bottom", "localSecond" : "zKU5HUVsU9W1.top" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.left", "localSecond" : "zKU5HUVsU9W1.right" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.top" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.bottom.start", "localSecond" : "zKU5HUVsU9W1.left.start" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.bottom.end", "localSecond" : "zKU5HUVsU9W1.right.start" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.top.start", "localSecond" : "zKU5HUVsU9W1.left.end" });
                    }
                    {
                        skConstraint(sketch, "zKU5HUVsU9W1.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.top.end", "localSecond" : "zKU5HUVsU9W1.right.end" });
                    }
                    {
                        var TDpXKedxTPvXKC_query;
                        TDpXKedxTPvXKC_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "zKU5HUVsU9W1.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.middle", "externalSecond" : qUnion([TDpXKedxTPvXKC_query]) });
                    }
                    {
                        skConstraint(sketch, "dByM5bW0EAhL", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.45423895848231366, "labelDistance" : 0.0037088471720401854 * meter });
                    }
                    {
                        skConstraint(sketch, "mNFD1nw1HYsd", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "zKU5HUVsU9W1.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4093486556527189, "labelDistance" : 0.00851484251022336 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFLm4ELUO74RPfeR_0);
                    skSolve(sketch);
                }
            };
        try(features.FLm4ELUO74RPfeR_0(id));
        features.F5OzyXPQDJx3mn1_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vZegRlALYDfQBC_query;
                    vZegRlALYDfQBC_query = qSketchRegion(id + "FLm4ELUO74RPfeR_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "F5OzyXPQDJx3mn1_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([vZegRlALYDfQBC_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F5OzyXPQDJx3mn1_0(id));
        features.Fqa8WizXsUSDUPc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var mBTumWKSIICnhf_query;
                    mBTumWKSIICnhf_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLm4ELUO74RPfeR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$zKU5HUVsU9W1bottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F5OzyXPQDJx3mn1_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var LApVIBImnNawdH_query;
                    LApVIBImnNawdH_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLm4ELUO74RPfeR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$zKU5HUVsU9W1topC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F5OzyXPQDJx3mn1_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var jswbwRrWijUmRC_query;
                    jswbwRrWijUmRC_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLm4ELUO74RPfeR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$zKU5HUVsU9W1bottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F5OzyXPQDJx3mn1_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var wogFJbiHRvbzfo_query;
                    wogFJbiHRvbzfo_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLm4ELUO74RPfeR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$zKU5HUVsU9W1topC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F5OzyXPQDJx3mn1_0opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "Fqa8WizXsUSDUPc_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([mBTumWKSIICnhf_query, LApVIBImnNawdH_query, jswbwRrWijUmRC_query, wogFJbiHRvbzfo_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value });
                }
            };
        try(features.Fqa8WizXsUSDUPc_1(id));
        features.FhFIzM6Nt0TniO4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFhFIzM6Nt0TniO4_1 = { "43cPi3AEd0Mk.bottom" : [1.3486624233134917E-4, -6.250000000000001E-4, -1.0, -1.2246467991473532E-16, -4.901337576686509E-4, 7.598662423313491E-4], "43cPi3AEd0Mk.top" : [0.0, 6.25E-4, -1.0, 0.0, -6.249999999999996E-4, 6.249999999999999E-4], "43cPi3AEd0Mk.left" : [6.25E-4, -8.764358593579607E-20, -1.8369701987210302E-16, 1.0, -6.25E-4, 6.25E-4], "43cPi3AEd0Mk.right" : [-6.25E-4, -6.002407374829777E-20, -1.8369701987210302E-16, 1.0, -6.250000000000001E-4, 6.249999999999999E-4], "43cPi3AEd0Mk.middle" : [0.0, 0.0] };
                    {
                    }
                    var CdZWPBIfAMQpcB_query;
                    CdZWPBIfAMQpcB_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FhFIzM6Nt0TniO4_1", { "sketchPlane" : qUnion([CdZWPBIfAMQpcB_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "43cPi3AEd0Mk.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "43cPi3AEd0Mk.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "43cPi3AEd0Mk.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "43cPi3AEd0Mk.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "43cPi3AEd0Mk.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "43cPi3AEd0Mk.middle", "localEntity1" : "43cPi3AEd0Mk.top.start", "localEntity2" : "43cPi3AEd0Mk.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "43cPi3AEd0Mk.middle", "localEntity1" : "43cPi3AEd0Mk.top.end", "localEntity2" : "43cPi3AEd0Mk.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.top", "localSecond" : "43cPi3AEd0Mk.left" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.bottom", "localSecond" : "43cPi3AEd0Mk.top" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.left", "localSecond" : "43cPi3AEd0Mk.right" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.top" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.bottom.start", "localSecond" : "43cPi3AEd0Mk.left.start" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.bottom.end", "localSecond" : "43cPi3AEd0Mk.right.start" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.top.start", "localSecond" : "43cPi3AEd0Mk.left.end" });
                    }
                    {
                        skConstraint(sketch, "43cPi3AEd0Mk.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.top.end", "localSecond" : "43cPi3AEd0Mk.right.end" });
                    }
                    {
                        var PJnqhshPaKSOOA_query;
                        PJnqhshPaKSOOA_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "43cPi3AEd0Mk.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.middle", "externalSecond" : qUnion([PJnqhshPaKSOOA_query]) });
                    }
                    {
                        skConstraint(sketch, "Fdp4n1r7P6j3", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.25 * millimeter), 'expression' : "1.25 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6629627647627441, "labelDistance" : 0.0027941560292551147 * meter });
                    }
                    {
                        skConstraint(sketch, "fFeKHgNvENQU", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "43cPi3AEd0Mk.top", "localSecond" : "43cPi3AEd0Mk.left" });
                    }
                    skSetInitialGuess(sketch, initialGuessFhFIzM6Nt0TniO4_1);
                    skSolve(sketch);
                }
            };
        try(features.FhFIzM6Nt0TniO4_1(id));
        features.FxhzmK4vqSN59l7_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dsnuxaAokhZgmg_query;
                    dsnuxaAokhZgmg_query = qSketchRegion(id + "FhFIzM6Nt0TniO4_1", true);
                    var zsecwmYajJuMSc_query;
                    zsecwmYajJuMSc_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OOIEJWqQDdQ64kJEjVTIRTiVPz1BZnppTMed7/d7/Uyt+D9KqpmazFiQCZrnqfydOVaqsLlmttka/xHoqYUjIwgQG/p+fYmcWlIfZf6zp7NQFXyJAt+qW3TGbbEHEShpW66rzkH+jcwE6i7pCyFs6y1qvrlFBykduQFfguoUlQPSS+bG+BlNmGEDMaw2OQm3cTBxMTwKDAZ/shKBGWr/t3FeRBlwNY0clYJ9SMv2jMB9ZfQh3NvwMvYoSW6r2NrFX/U8WxHUqW1yjvPaKKFY5zgFDmmeMCMvRJjMAKtyie4CRdx1E8OLGi7OWs0nXEbfh64+/7ISftgM1hYwb35DN/dt9soL0gyVCW96eqaCUzbJtmOhlHSPf4CS5SOJQ==",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "FxhzmK4vqSN59l7_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([dsnuxaAokhZgmg_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([zsecwmYajJuMSc_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FxhzmK4vqSN59l7_1(id));
        features.Fy3fAiVEiuYJSq6_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFy3fAiVEiuYJSq6_1 = {};
                    {
                    }
                    var jMwkgsaGgGBbqF_query;
                    jMwkgsaGgGBbqF_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrYx2DgPqIEJWqgBdo6xMTJGqmQijEqfj1BZ3pS2d8vNu9vd19mVmwvYi63diMGJDLhheZPF64lqr0uOYO2Rj/kbitBCMjCNFf+IGzTj0a0cCjgbtjU1C1PMqSnxvHdIcbi3EQpZa67a9mHOjfwEyg3oKyDE6y0ap+LCfgInViPww6QFWivr/085kBfu4QRsjAhvm6MOk6CccmRgeB6fBH1iKsuu/ffZy7UA5sRWN3mdIg9uMdE9B8Cb0/PQz4Odt3QrdVYi2T9yaZfpBMaa2K3jOaaKGNY5wgxwz3mLNXYgxGoFX1BDfhLA76CcGCrpuTRtO1u/Bzx6U9iY1BNkzzWsc4cbNHxinMrfDWfkZb7+06KkqSDlVFr7q+5AKzviUnSnuFX2bLkOw=",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "Fy3fAiVEiuYJSq6_1", { "sketchPlane" : qUnion([jMwkgsaGgGBbqF_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skSetInitialGuess(sketch, initialGuessFy3fAiVEiuYJSq6_1);
                    skSolve(sketch);
                }
            };
        try(features.Fy3fAiVEiuYJSq6_1(id));
        features.FhxGbY25YlYrv30_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFhxGbY25YlYrv30_1 = { "E5xw4eBQRYd9.bottom" : [-2.5798800767241154E-4, 0.0011000000000000003, -1.0, 3.282573095368369E-16, -0.001357988007672412, 8.420119923275885E-4], "E5xw4eBQRYd9.top" : [-5.427226734268389E-19, -0.0011000000000000003, -1.0, 3.282573095368369E-16, -0.0011000000000000007, 0.0010999999999999996], "E5xw4eBQRYd9.left" : [0.0011, 2.1984012721481663E-4, -1.4456028966473392E-16, -1.0, -8.801598727851833E-4, 0.0013198401272148173], "E5xw4eBQRYd9.right" : [-0.0011000000000000003, -3.185685541723353E-4, -1.4456028966473392E-16, -1.0, -0.0014185685541723359, 7.814314458276646E-4], "E5xw4eBQRYd9.middle" : [0.0, 0.0], "xVEULRAYKhb9" : [0.0011, -0.0011000000000000007, 1.0, 0.0, 5.0E-4, -1.0], "WMhcll2mZmU5" : [0.0011000000000000005, 0.0010999999999999998, 1.0, 0.0, 5.0E-4, -1.0], "gnRuexZRMsTU" : [-0.0011, 0.0011000000000000005, 1.0, 0.0, 5.0E-4, -1.0], "STAudFtQ6mCj" : [-0.0011000000000000003, -0.0010999999999999998, 1.0, 0.0, 5.0E-4, -1.0] };
                    {
                    }
                    var LxfjcIcRwEeUpS_query;
                    LxfjcIcRwEeUpS_query=qCompressed(1.0,"&588$eJy1Utt2ojAU/ZnMoy4SbvKIEFpaBZpgW59YXGLNqgJC7FS/fgJqq7WrD7NmXrjs5Oyz9z7n11gHD1vW7KY6hQgUvE3XGX/ZpoJXpZuK1IZTdH0S72pGRyAOo3AS3szlJysFF5y1tmEjR5FsGShYw99Y4TXVWiKGRLIVK4sDYsPuFlE6fgIpVEFI/Bs/sCeJiyMcuDhw5tQCVcNfeJmu2iNteui06xSMU4A/fqgGsHuDZZclb0XV7I4aHYLt2A8DeVDVrOnl+8UYAb+wZV84NIA3WWt4MgtNjUQLRhLlN29YWMvumy6anqgA9B7Hzm2Cg9iP55SB9pWJfHkQ4Bc0l0T7+5l+O3tsZ9YTzCoheuM6GRGLpCQjOWFkQaBCIKQDaAw1sGIL8XnsLA6KLODp4X73HD24d+/quoSJUtX4XTTbQhLICOgTjuLkaPcYql+Kqg/VOIVKDGLaGoHqjyJUIKqaQP3HSzqQY1hKqU4qc/ZsB3fXqAl4S0XaiFhWwFRqk3nbUdJfuLI1At4mHT3x/XM7o+4syhNY1R5frZjoXY0ncuy9q+taE3g7dWHzR8y38zu6MRLI13XDy67UBP40In4Qu/CwJUTrc9Avl6zPQ75VgtCZ0043gRmBjKD0DEe5xFFxhqiKRFRIVPWizTk97OhPFcj8ksult+/55FOKRNaVcng5oVMyAwiBt/T8/dQIhBKXPNQS+DG8fDhACtDUPOKqjQtl+ioZkPGVIgfe+3K/vtfeNjTQrZXZUXws2jfjHKja0JSLmlXViqVlVY8PH7LKAnISmFDsxP/KK9H0z3VUkRRsgTMfROtGpZ2PSu8i0NF/E4DQ3wpwB/C88oj+AS4lp1Q=",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "FhxGbY25YlYrv30_1", { "sketchPlane" : qUnion([LxfjcIcRwEeUpS_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "E5xw4eBQRYd9.bottom", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "E5xw4eBQRYd9.top", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "E5xw4eBQRYd9.left", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "E5xw4eBQRYd9.right", { "construction" : true, "index" : "0" });
                    skPoint(sketch, "E5xw4eBQRYd9.middle", { "construction" : true, "index" : "0" });
                    skCircle(sketch, "xVEULRAYKhb9", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "WMhcll2mZmU5", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "gnRuexZRMsTU", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "STAudFtQ6mCj", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "E5xw4eBQRYd9.middle", "localEntity1" : "E5xw4eBQRYd9.top.start", "localEntity2" : "E5xw4eBQRYd9.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "E5xw4eBQRYd9.middle", "localEntity1" : "E5xw4eBQRYd9.top.end", "localEntity2" : "E5xw4eBQRYd9.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.top", "localSecond" : "E5xw4eBQRYd9.left" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.bottom", "localSecond" : "E5xw4eBQRYd9.top" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.left", "localSecond" : "E5xw4eBQRYd9.right" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.top" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.bottom.start", "localSecond" : "E5xw4eBQRYd9.left.start" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.bottom.end", "localSecond" : "E5xw4eBQRYd9.right.start" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.top.start", "localSecond" : "E5xw4eBQRYd9.left.end" });
                    }
                    {
                        skConstraint(sketch, "E5xw4eBQRYd9.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.top.end", "localSecond" : "E5xw4eBQRYd9.right.end" });
                    }
                    {
                        var TqLrifFcEhLNoI_query;
                        TqLrifFcEhLNoI_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "E5xw4eBQRYd9.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.middle", "externalSecond" : qUnion([TqLrifFcEhLNoI_query]) });
                    }
                    {
                        skConstraint(sketch, "CshLSM5F0EYU", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "E5xw4eBQRYd9.left", "localSecond" : "E5xw4eBQRYd9.bottom" });
                    }
                    {
                        skConstraint(sketch, "xVEULRAYKhb9.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "xVEULRAYKhb9.center", "localSecond" : "E5xw4eBQRYd9.top.start" });
                    }
                    {
                        skConstraint(sketch, "WMhcll2mZmU5.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "WMhcll2mZmU5.center", "localSecond" : "E5xw4eBQRYd9.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "gnRuexZRMsTU.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "gnRuexZRMsTU.center", "localSecond" : "E5xw4eBQRYd9.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "STAudFtQ6mCj.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "STAudFtQ6mCj.center", "localSecond" : "E5xw4eBQRYd9.top.end" });
                    }
                    {
                        skConstraint(sketch, "GeM1oNJkFn4b", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "xVEULRAYKhb9", "localSecond" : "WMhcll2mZmU5" });
                    }
                    {
                        skConstraint(sketch, "gehIydmYELyp", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "gnRuexZRMsTU", "localSecond" : "WMhcll2mZmU5" });
                    }
                    {
                        skConstraint(sketch, "YBOZaa8rytkG", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "gnRuexZRMsTU", "localSecond" : "STAudFtQ6mCj" });
                    }
                    {
                        skConstraint(sketch, "WyIGaFVkhzNm", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "WMhcll2mZmU5", "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "labelRatio" : 2.590193061819822, "labelAngle" : -0.3882789771122276 * radian });
                    }
                    {
                        var NMthDICsqAiSKX_query;
                        NMthDICsqAiSKX_query=qCompressed(1.0,"&1c4$eJx9UNFygjAQ/JnrYx2DgPqIEJWqgBdo6xMTJGqmQijEqfj1BZ3pS2d8vNu9vd19mVmwvYi63diMGJDLhheZPF64lqr0uOYO2Rj/kbitBCMjCNFf+IGzTj0a0cCjgbtjU1C1PMqSnxvHdIcbi3EQpZa67a9mHOjfwEyg3oKyDE6y0ap+LCfgInViPww6QFWivr/085kBfu4QRsjAhvm6MOk6CccmRgeB6fBH1iKsuu/ffZy7UA5sRWN3mdIg9uMdE9B8Cb0/PQz4Odt3QrdVYi2T9yaZfpBMaa2K3jOaaKGNY5wgxwz3mLNXYgxGoFX1BDfhLA76CcGCrpuTRtO1u/Bzx6U9iY1BNkzzWsc4cbNHxinMrfDWfkZb7+06KkqSDlVFr7q+5AKzviUnSnuFX2bLkOw=",id);
                        var WGEfQDYTRuVONq_query;
                        WGEfQDYTRuVONq_query=qCompressed(1.0,"&299$eJx9UVlzmzAQ/jPbR3sQp3nEIBJqc0TCSfPEcMhBE4MIyKntXx9ht5lpOpM3rXa/a/fH2oKHIxvPsUUraNjI31kTjqLzdF+LbYp0aPhUdhV/OZaSiz4oZemhWP+/k58HRpEBKYnuosTbFgHOcBLgxH+mLoiRv/C+PEyeqYgtWgLrJZfnGbUuAX8W1AQc3GHlpuWTFOPtcwU+wV4epYlqiIGNV8moWesQNR6iCC1tCLedibe71DFJtmek0H7zkaWDUn+bI16JGqAbnPv3BU7yKH+mDKZXJuv2ZiBqaK2ILpuddb97nHbuE6qElKKbPROL2MQhK+KSitSkIYwukLE0QIrhm74JB7aX3wxYoHbTSmL5jgofej6eh6gDfKKyHGVOXL++ZXQhtNLL+Vf2EPw8GV2PCk0M+CTHY8NIPW/Jy4qZ4SqH5kMRnRjE9NC/Bv4SLhiEbRhdYjuRWt7z1CzQH2v1coFWYBp1xg0PN1r8quCo/IJHewhP7aXbmO9vNLHcgzMTqPPSJ5zlVy9fVBe6vXRUkkqIAyt7MaxvD4VyIUpyTCj28w9xbM+Z",id);
                        skConstraint(sketch, "WHQTd2FgFp9x", { "constraintType" : ConstraintType.CENTERLINE_DIMENSION, "index" : "0", "name" : "", "externalSecond" : qUnion([qCoEdge(NMthDICsqAiSKX_query, WGEfQDYTRuVONq_query)]), "localFirst" : "E5xw4eBQRYd9.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.7 * millimeter), 'expression' : "0.7 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : -2.697372428225066, "labelDistance" : 5.4002575993037346E-5 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFhxGbY25YlYrv30_1);
                    skSolve(sketch);
                }
            };
        try(features.FhxGbY25YlYrv30_1(id));
        features.FrUxqlCFecwJYyc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var KhVqoixvdzUdad_query;
                    KhVqoixvdzUdad_query = qSketchRegion(id + "FhxGbY25YlYrv30_1", true);
                    var fdtpbGgbKEjrUL_query;
                    fdtpbGgbKEjrUL_query=qCompressed(1.0,"&207$eJx9UMFygjAU/JnXYx0jRMoRMVjGAjbh4okJJJWMSjDEtvbrG2Gml854y8u+3X27TysM71dpbhlmNQhp1KcUidHneJ4tGVqAUAM/1+pw5Vbpbs0tj1C2+I+Ut14y5EFB002aR2/VmuxIviZ5vGchaKMOquOnIfKdMGYcZGeVvd1ZKw7kb2A+kPWGuFtaNVhtps8XiCmJyrTIHaB7aUbLVKwWkIoIMYRmS0jaJP3Jlrmdl50q/Ap9KSOL3rlf7gFHIQFsS8r4tSJ5mZZ7JmE4Stu00wGpYI0T8r1mp7yIiHl2rLW1YxmYYrqkAX2hIa1pQwWV7Bl5Mw+s7h/gPpzkh32wgMF101qK48CFT6KY3JdYAGpglhub0DBupowhJN/tz3nrf15YjsNTUCHdk29rrkLS5t5StKtGBUwRn7xG7jOSs8DRa61Pkne6X00PR/IhLnb7X0aMpro=",id);
                    var FrzKYndkgnZXDr_query;
                    FrzKYndkgnZXDr_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OOIEJWqQDdQ64kJEjVTIRTiVPz1BZnppTMed7/d7/Uyt+D9KqpmazFiQCZrnqfydOVaqsLlmttka/xHoqYUjIwgQG/p+fYmcWlIfZf6zp7NQFXyJAt+qW3TGbbEHEShpW66rzkH+jcwE6i7pCyFs6y1qvrlFBykduQFfguoUlQPSS+bG+BlNmGEDMaw2OQm3cTBxMTwKDAZ/shKBGWr/t3FeRBlwNY0clYJ9SMv2jMB9ZfQh3NvwMvYoSW6r2NrFX/U8WxHUqW1yjvPaKKFY5zgFDmmeMCMvRJjMAKtyie4CRdx1E8OLGi7OWs0nXEbfh64+/7ISftgM1hYwb35DN/dt9soL0gyVCW96eqaCUzbJtmOhlHSPf4CS5SOJQ==",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FrUxqlCFecwJYyc_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([KhVqoixvdzUdad_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([fdtpbGgbKEjrUL_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([FrzKYndkgnZXDr_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FrUxqlCFecwJYyc_1(id));
        features.FYUBqXXqOEWeWSb_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WHIbLBuqZOUqJA_query;
                    WHIbLBuqZOUqJA_query=qCompressed(1.0,"&253$eJxlkV2PoyAYhf8Me9mJ+FHrpUXsurNqF5xM3BujQFoyVizajp1fv6jJZnfmAgK8nHOeF77tPfDrJvQj3dIGcKHlXfBYq0toIyv1iDXPFNqAy6G+NPJ0q0epuqge6xCm9tdK8egFhQ7ISXJIsvBnFeEjziKcoZIGQGl5kl3dDiFcjGsgulGOj1m1rwH+u6EuwNEBG6azHEal18MdQASHRZJnpqB6oZfIhO9tkPAQUgiftiA+x8lHus1Gq+hk7lbwXWqR9yb9Oje6GHFAn3GBvlc4K5KipAIMb2Jk5xUg4ZQZI9dhR+mEmFvpW6PGUV2Ih3xDFocIE5/sSIDYmhqAeDp/XJ7d+5VmXtD6FVQ9nkZ944Iw0yZ9xceiWoQege4/6g30n3xj0CjVirpT/X5dGJkLUH4sl3+A82sTmzjEXZ/O2Gz/Z9gI0/p0aErbK9tS3x2rgoQRTgRl4NSRm5h+k3QoXj4TzFq4A7F+ma4tigV7/1E+2CKG/qecjW2by40ZDBjCACRZgQnFqDC0g+Qisv8Awue7HA==",id);
                    var NWgAFGurrBzeSp_query;
                    NWgAFGurrBzeSp_query=qCompressed(1.0,"&252$eJxlkV2TmyAYhf8MvUxG/Ijx0iCmdqtJgZ2OvXEUmMisUYMma/bXF3Wm024vYICXc87zwpeDB37cpX6mO1oBIbV6SBHr7hrayEo9Ys0zhTYQaiivlbrcy1F1bVSOZQhT+/8Ke/aSQgecSHJMsvB7EeEzziKcoZwGoNPqotqyGUK4GJdAtqMan7PqUAL8Z0NdgKMjNky1GsZOr4d7gAgOWXLKTKHrpV4iE3GwQSJCSCHc7kBcx8lHustGi7Xq5BbwXWl56k36bW50MRKAvmCGvhY4YwnLqQTDmxx5vQIkgvKtB1yHn5UTYmGlb4a7HomHfAMWhwgTn+xJgPgaGoB4qj+uL+7jRjMvaPwCdj2eRn0XknDTJf2Jz6xYhB6B7l/qDfS3vjGouq6RZdv1h3VhZC5Ap3O+fAOcH5vYxCHu+nLGZvcvw0aazqdjldte3uT64VgFJJwIIikHl5bc5fSLpAN7/Uwwa+EexPp1ujUolvz9W/7kixj6n3I2tm0uV2ZwYAgDkGQME4oRM7SDEjKCvwHUdrqj",id);
                    var vnDzlQhAMgjVaP_query;
                    vnDzlQhAMgjVaP_query=qCompressed(1.0,"&252$eJxlkV2TmyAYhf8MvUxG/EwuDWJqt2oW2Ol45SgwK12jBk022V9f1JlOu3sBA7ycc54Xvh088HyV+pH6tAZCanWTItb9ObSRlXrEmmcKbSDUWJ1r9XqtJtV3UTVVIUztrxX2GCSFDshJckyy8GcZ4RPOIpyhgu5Br9Wr6qp2DOFiXAHZTWp6zKpDBfDfDXUBjo7YMDVqnHq9Hu4AIjhkSZ6ZQj9IvUQm4mCDRISQQrj1QdzEyUfqZ5PFOpW7JXxXWuaDSb/MjS5GAtAnzND3EmcsYQWVYHyTE29WgERQvvWA6/CTckIsrPTNcDcT8VBgwOIQYRKQHdkjvobuQXxvPs5P7u1CM2/fBiXsB3yf9FVIwk2X9Bc+sXIRegS6/6g3MNgGxqDu+1ZWXT8c1oWRuQDlp2L5Bjg/NrGJQ9z15YyN/z/DRprO78e6sL2iLfTNsUpIOBFEUg4oC68inp79M/r9mWDWwh2I9cv90qJY8vcfxYMvYhh8ytnYtrlcm8GBIdyDJGOYUIyYoR2VkJH9B6YnujI=",id);
                    var DjXKjwXtmYvslb_query;
                    DjXKjwXtmYvslb_query=qCompressed(1.0,"&250$eJxlkV2TmyAYhf8MvUxG/IyXBjG1WzUL7HS8clSYDV0jRkk22V9f1JlOu3sBA7ycc54Xvu098HwV4yPzaQO4GOVN8GRU58hGVuYRa54ptAGXU31u5Ou11lL1ca3rCGb21wp7DIJCBxQkPaR59LOK8RHnMc5RSUOgRvkq+7qbIrgY10D0WurHrNrXAP/dUBfg+IAN00lOWo3r4Q4ggiOWFrkpqEGMS2TK9zZIeQQphFsfJKck/cj8XFusl4VbwXc5imIw6Ze50cWIA/qEGfpe4ZylrKQCTG9Ct6cVIOW03TrAddqjdCLMrexNq4F4KDBYSYQwCciOhKhdI0OQ3E8f5yf3dqG5F3ZBBdWA73q8ckFa0yP9hY+sWoQege4/6g0MtoExaJTqRN2rYb8ujMwFqDiWyyfA+amJTRziru9mbPz/GTbC9H0/NKXtlV053hyrgqQlnAjaAsqiK0/0s39Gvz8TzFq4A8n4cr90KBHt+4/y0S5iGHzK2di2udyY0QJDGII0Z5hQjJihnSQXsf0H8t25ZQ==",id);
                    var xNeLxKqongsqks_query;
                    xNeLxKqongsqks_query=qCompressed(1.0,"&250$eJxlkV1zoyAYhf8Me5mM+BHjpUHMuqmaBduOV44CU5kaNWhS019f1Jmd3e4FDPByznle+HFwwO+bUI94RyvAhZJ3wUPVXXwTGbFDjHmm0ARcDuWlkm+3cpRdG5Rj6cPY/L+SPXpBoQVSEh2jxH8qAnzGSYATlFMPdEq+ybZsBh8uxiUQ7SjHx6w6lAD/2VAb4OCINVMth7FT6+EeIIL9LEoTXeh6oZbIiB9MEHEfUgi3OxDWYfQZ75LRyFqZ2gX8kEqkvU6/zo0uRhzQE87QzwInWZTlVIDhXYysXgEiTtnWArbFztLyMTfi97HriYNcjRX6CBOX7ImH2BrpgXCqPy8n+36lieM1bgG7Hk+junFBmO6RvuJzVixCh0D7L/UGultXG1Rd14iy7frDutAyG6D0nC+fAOenJiaxiL2+m7bZ/cuwEbrv6VjlppM3ubpbRgEJI5wIysD0gp+fiJ+f6sr7TjBr4R6E6nm6NigU7ONX/mCLGLrfcjamqS9XejCgCT0QJRkmFKNM0w6SiwB+AeGAuTY=",id);
                    var LCtOmTdTQlHWks_query;
                    LCtOmTdTQlHWks_query=qCompressed(1.0,"&251$eJxlkV2TmyAYhf8MvUxG/Ijx0iCmNqum4G7HK0eBrswaNWiyZn99UWc67e4FDPByznle+HZwwM+bUI94RyvAhZJ3wUPVXXwTGbFDjHmm0ARcDuWlkq+3cpRdG5Rj6cPY/FrJHr2g0AIpiY5R4j8VAT7jJMAJyqkHOiVfZVs2gw8X4xKIdpTjY1YdSoD/bqgNcHDEmqmWw9ip9XAPEMF+FqWJLnS9UEtkxA8miLgPKYTbHQjrMPqId8loZK1M7QK+SyXSXqdf50YXIw7oCWfoe4GTLMpyKsDwJkZWrwARp2xrA9tiZ2n5mBvxWyN+j8RBruYKfYSJS/bEQ2zN9EA41R+Xk32/0sTxGreAXY+nUd24IEw3SX/hc1YsQodA+x/1BrpbVxtUXdeIsu36w7rQMhug9JwvvwDntyYmsYi9Ppy22f3PsBG68elY5aaTN7m6W0YBCSOcCMrA9IKfn4ifn+rK+0wwa+EehOp5ujYoFOz9R/5gixi6n3I2pqkvV3owoAk9ECUZJhSjTNMOkovA/AOrULmQ",id);
                    var ENErvwOkHoPlbo_query;
                    ENErvwOkHoPlbo_query=qCompressed(1.0,"&251$eJxlkUuPmzAUhf/M7TIR5hGSJQGT0imQ2oxGdIPAdgdreMWQTDK/vgakqp0ubNm+Pud81/5ydODHVahHvKMVcKHkTfBQ9a1n+kbsEGOeKTKBy7FsK/l6LSfZd0E5lR6Kzf8r2WMQFFmQkugUJd73IsBnnAQ48XN6gF7JV9mVzeihxbgE0U1yesyqYwn4z4bagIMT1ky1HKderYd78An2sihNdKEfhFoiI340IeIeoghtdxDWYfQR75LJyDqZ2gV6l0qkg06/zI0uRhzoE878rwVOsijLqYDxTUysXgEiTtnWBttiZ2l5mBvxWyN+TcTxXc0Vej4mLtmTg8/WzAOE9/qjfbJvF5o4h8YtUD/g+6SuXBCmm6Qv+JwVi9AhyP5LvUHu1tUGVd83ouz64bgutMwGPz3nyy+g+a2JSSxirw+nbXb/MmyEbvx+qnLTyZtc3SyjQIQRTgRl8BLXrGnM9mf77HwmmLVoD6F6vl8aPxTs/Vv+YIsYuZ9yNqapL1d6MNCEB4iSDBOK/UzTjpKLAP0GyEC52A==",id);
                    var QmncYidnOfsKfu_query;
                    QmncYidnOfsKfu_query=qCompressed(1.0,"&253$eJxlkV1zoyAYhf8Me5mO+BGTS4OYul01C3Y69sZRYCpTFaMkTfrrizqzs9u9gAFezjnPCz8OHvh9EeM92dIacDHKq+DRqLrARlbiEWueKbQBl1PV1fLtUmmp+rDSVQAT+/9Kfh8EhQ7ISHyM0+BXGeITTkOcooLugRrlm+yrdgrgYlwB0Wup77PqUAH8Z0NdgMMjNkyNnLQa18MdQAQHeZylpqAGMS6RMT/YIOYBpBA+bEHURPFnsk21lfcyc0v4IUeRDSb9PDe6GHFAn3COHkuc5nFeUAGmd6FZswLEnDJj5DrsJJ0Acyt5r5XWqiMe8g1ZFCBMfLIje8TW1D2Ibs1n9+RezzT19q1fQjXgmx4vXBBm2qQv+JSXi9Aj0P1LvYH+g28MaqVaUfVqOKwLI3MByk7F8g9wfm1iE4e469MZm+2/DBthWr8d68L2irYYr45VQsIIJ4Iy8JI0rG3t7rV79r4TzFq4A9H4fDu3KBLs42dxZ4sY+t9yNrZtLtdmMGAI9yBOc0woRrmhnSQXIfwCoCu6xA==",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "FYUBqXXqOEWeWSb_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([WHIbLBuqZOUqJA_query, NWgAFGurrBzeSp_query, vnDzlQhAMgjVaP_query, DjXKjwXtmYvslb_query, xNeLxKqongsqks_query, LCtOmTdTQlHWks_query, ENErvwOkHoPlbo_query, QmncYidnOfsKfu_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FYUBqXXqOEWeWSb_1(id));
        features.FjUoZ4TXBUaRCMh_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var QdsFWwRrJSjBlW_query;
                    QdsFWwRrJSjBlW_query=qCompressed(1.0,"&207$eJx9UMFygjAU/JnXYx0jRMoRMVjGAjbh4okJJJWMSjDEtvbrG2Gml854y8u+3X27TysM71dpbhlmNQhp1KcUidHneJ4tGVqAUAM/1+pw5Vbpbs0tj1C2+I+Ut14y5EFB002aR2/VmuxIviZ5vGchaKMOquOnIfKdMGYcZGeVvd1ZKw7kb2A+kPWGuFtaNVhtps8XiCmJyrTIHaB7aUbLVKwWkIoIMYRmS0jaJP3Jlrmdl50q/Ap9KSOL3rlf7gFHIQFsS8r4tSJ5mZZ7JmE4Stu00wGpYI0T8r1mp7yIiHl2rLW1YxmYYrqkAX2hIa1pQwWV7Bl5Mw+s7h/gPpzkh32wgMF101qK48CFT6KY3JdYAGpglhub0DBupowhJN/tz3nrf15YjsNTUCHdk29rrkLS5t5StKtGBUwRn7xG7jOSs8DRa61Pkne6X00PR/IhLnb7X0aMpro=",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FjUoZ4TXBUaRCMh_1", { "entities" : qUnion([QdsFWwRrJSjBlW_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FjUoZ4TXBUaRCMh_1(id));
        features.FaLuTtIqfBSkV2i_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var EHoXqvjmCiqWDC_query;
                    EHoXqvjmCiqWDC_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FhFIzM6Nt0TniO4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$43cPi3AEd0MkbottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FxhzmK4vqSN59l7_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var ldSEvfKctDefyR_query;
                    ldSEvfKctDefyR_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FhFIzM6Nt0TniO4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$43cPi3AEd0MkbottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FxhzmK4vqSN59l7_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var ManBDfqoaEIfny_query;
                    ManBDfqoaEIfny_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FhFIzM6Nt0TniO4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$43cPi3AEd0MktopC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FxhzmK4vqSN59l7_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var qYwCtGBoCyRNnx_query;
                    qYwCtGBoCyRNnx_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FhFIzM6Nt0TniO4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$43cPi3AEd0MktopC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FxhzmK4vqSN59l7_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "FaLuTtIqfBSkV2i_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([EHoXqvjmCiqWDC_query, ldSEvfKctDefyR_query, ManBDfqoaEIfny_query, qYwCtGBoCyRNnx_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FaLuTtIqfBSkV2i_1(id));
        features.FuJaAP83GGlNabG_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFuJaAP83GGlNabG_1 = { "5iKdRomGdGyE" : [-0.0011695056320699042, 0.004225643174483032, 0.4999999999999998, -0.8660254037844389, -8.941502433220919E-4, 0.0023390112641398122], "2Aic2pqAldel" : [8.467228056384011E-4, 0.0036665669192929773, 0.4999999999999998, 0.8660254037844388, -0.0016934456112768011, 0.001539715896185103], "3HM0QDjYHdIa" : [3.952023680271437E-4, 0.005, -1.0, -1.2246467991473532E-16, -0.0012213783857038087, 0.0020117831217580937] };
                    {
                    }
                    var DbPtXbVNFJVoYQ_query;
                    DbPtXbVNFJVoYQ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "FuJaAP83GGlNabG_1", { "sketchPlane" : qUnion([DbPtXbVNFJVoYQ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "5iKdRomGdGyE", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "2Aic2pqAldel", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "3HM0QDjYHdIa", { "construction" : false, "index" : "0" });
                    {
                        var MjHwqAsuQbkASu_query;
                        MjHwqAsuQbkASu_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "5iKdRomGdGyE.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "5iKdRomGdGyE.end", "externalSecond" : qUnion([MjHwqAsuQbkASu_query]) });
                    }
                    {
                        skConstraint(sketch, "2Aic2pqAldel.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2Aic2pqAldel.start", "localSecond" : "5iKdRomGdGyE.end" });
                    }
                    {
                        skConstraint(sketch, "3HM0QDjYHdIa.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3HM0QDjYHdIa.start", "localSecond" : "2Aic2pqAldel.end" });
                    }
                    {
                        skConstraint(sketch, "3HM0QDjYHdIa.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3HM0QDjYHdIa.end", "localSecond" : "5iKdRomGdGyE.start" });
                    }
                    {
                        skConstraint(sketch, "R3ILAsiyg8vB", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "3HM0QDjYHdIa" });
                    }
                    {
                        skConstraint(sketch, "wzaVSsCl0goF", { "constraintType" : ConstraintType.ANGLE, "index" : "0", "name" : "", "localFirst" : "5iKdRomGdGyE", "localSecond" : "2Aic2pqAldel", "clockwise" : true, "aligned" : false, "flipped" : true, "labelAngle" : -0.5123256926431298 * radian, "labelDistance" : 1.5037223839069105E-4 * meter, "angle" : { 'value' : try(60 * degree), 'expression' : "60 deg" }.value });
                    }
                    {
                        skConstraint(sketch, "qNVvBoI6at28", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "2Aic2pqAldel", "localSecond" : "5iKdRomGdGyE" });
                    }
                    {
                        var nVeMEHhPiReUiw_query;
                        nVeMEHhPiReUiw_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "h6sKz0XakL07", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([nVeMEHhPiReUiw_query]), "localSecond" : "3HM0QDjYHdIa", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.6026193485426593, "labelDistance" : -0.006147684995085001 * meter });
                    }
                    {
                        var UqGqqRbNSdzwit_query;
                        UqGqqRbNSdzwit_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "JS1RyCzDBGqf", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([UqGqqRbNSdzwit_query]), "localSecond" : "5iKdRomGdGyE.end", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(2.2 * millimeter), 'expression' : "2.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6130250909303958, "labelDistance" : 0.005456295787897907 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFuJaAP83GGlNabG_1);
                    skSolve(sketch);
                }
            };
        try(features.FuJaAP83GGlNabG_1(id));
        features.FxIBYRU2ZbRXTh5_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFxIBYRU2ZbRXTh5_1 = { "2dYmzckj1KrY" : [0.0076581459178165605, 9.392363715473827E-4, -0.34202014332566893, 0.9396926207859083, -9.995144697016504E-4, 0.006044299306182364] };
                    {
                    }
                    var xRPbstRAOLOdvP_query;
                    xRPbstRAOLOdvP_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "FxIBYRU2ZbRXTh5_1", { "sketchPlane" : qUnion([xRPbstRAOLOdvP_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "2dYmzckj1KrY", { "construction" : false, "index" : "0" });
                    {
                        var rLsSvovEwSzpzT_query;
                        rLsSvovEwSzpzT_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "2dYmzckj1KrY.startSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "2dYmzckj1KrY.start", "externalSecond" : qUnion([rLsSvovEwSzpzT_query]) });
                    }
                    {
                        var WxOaubAhThuGVQ_query;
                        WxOaubAhThuGVQ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "ezmXFP3aoVJc", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([WxOaubAhThuGVQ_query]), "localSecond" : "2dYmzckj1KrY.start", "direction" : DimensionDirection.HORIZONTAL, "length" : 8.0 * millimeter, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.55133510613814, "labelDistance" : 0.003519308753311634 * meter });
                    }
                    {
                        var SdIhxxCpRzmXtl_query;
                        SdIhxxCpRzmXtl_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "yttT3vi9VPTU", { "constraintType" : ConstraintType.ANGLE, "index" : "0", "name" : "", "externalFirst" : qUnion([SdIhxxCpRzmXtl_query]), "localSecond" : "2dYmzckj1KrY", "angle" : { 'value' : try(-20 * degree), 'expression' : "-20 deg" }.value, "clockwise" : true, "aligned" : false, "flipped" : true, "labelAngle" : -0.5172906247905663 * radian, "labelDistance" : 0.006379538600021455 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFxIBYRU2ZbRXTh5_1);
                    skSolve(sketch);
                }
            };
        try(features.FxIBYRU2ZbRXTh5_1(id));
        features.FXXgjuYDIXG82PR_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var NZocuCSIeSYJCo_query;
                    NZocuCSIeSYJCo_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLm4ELUO74RPfeR_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$zKU5HUVsU9W1bottomR4R5R6R7S7$isStartFR8CbA1S11.9$F5OzyXPQDJx3mn1_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "FXXgjuYDIXG82PR_1", { "entities" : qUnion([NZocuCSIeSYJCo_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FXXgjuYDIXG82PR_1(id));
        features.FmBiOGmuJcPKleO_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var iLuFXpBTAmvTXa_query;
                    iLuFXpBTAmvTXa_query = qSketchRegion(id + "FuJaAP83GGlNabG_1", true);
                    var NyKYMvBkAdBizE_query;
                    NyKYMvBkAdBizE_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxIBYRU2ZbRXTh5_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$2dYmzckj1KrY",id);
                    var AbdDQjsixUUvKf_query;
                    AbdDQjsixUUvKf_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OOIEJWqQDdQ64kJEjVTIRTiVPz1BZnppTMed7/d7/Uyt+D9KqpmazFiQCZrnqfydOVaqsLlmttka/xHoqYUjIwgQG/p+fYmcWlIfZf6zp7NQFXyJAt+qW3TGbbEHEShpW66rzkH+jcwE6i7pCyFs6y1qvrlFBykduQFfguoUlQPSS+bG+BlNmGEDMaw2OQm3cTBxMTwKDAZ/shKBGWr/t3FeRBlwNY0clYJ9SMv2jMB9ZfQh3NvwMvYoSW6r2NrFX/U8WxHUqW1yjvPaKKFY5zgFDmmeMCMvRJjMAKtyie4CRdx1E8OLGi7OWs0nXEbfh64+/7ISftgM1hYwb35DN/dt9soL0gyVCW96eqaCUzbJtmOhlHSPf4CS5SOJQ==",id);
                    annotation { "Feature Name" : "Revolve 1" }
                    revolve(context, id + "FmBiOGmuJcPKleO_1", { "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "entities" : qUnion([iLuFXpBTAmvTXa_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "axis" : qUnion([NyKYMvBkAdBizE_query]), "oppositeDirection" : true, "angle" : { 'value' : try(180 * degree), 'expression' : "180 deg" }.value, "angleBack" : { 'value' : try(330 * degree), 'expression' : "330 deg" }.value, "defaultScope" : false, "booleanScope" : qUnion([AbdDQjsixUUvKf_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "endBound" : RevolveBoundingType.BLIND, "startBound" : RevolveBoundingType.BLIND, "fullRevolve" : false, "symmetric" : true, "hasStartBound" : false });
                }
            };
        try(features.FmBiOGmuJcPKleO_1(id));
        features.Funw5zlP8SlHjec_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WXzUkUCkhwWmWa_query;
                    WXzUkUCkhwWmWa_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R4R5R6R7R8RaRbRcRdSc$2Aic2pqAldelR4R5R6R7R8CbA1S11.9$FmBiOGmuJcPKleO_1opRevolveRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "Funw5zlP8SlHjec_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([WXzUkUCkhwWmWa_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value });
                }
            };
        try(features.Funw5zlP8SlHjec_2(id));
        features.FUwOqSjzyOZhjO5_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFUwOqSjzyOZhjO5_1 = { "7mggQbOOBRGC" : [0.0015374343807877527, 0.02, 1.0, 0.0, -0.03333335875441024, 0.03333335875441025] };
                    {
                    }
                    var BeSDEJuPPbBmgV_query;
                    BeSDEJuPPbBmgV_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FUwOqSjzyOZhjO5_1", { "sketchPlane" : qUnion([BeSDEJuPPbBmgV_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "7mggQbOOBRGC", { "construction" : false, "index" : "0" });
                    {
                        skConstraint(sketch, "7mggQbOOBRGC.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "7mggQbOOBRGC" });
                    }
                    {
                        var qOPPqbomtgfVhN_query;
                        qOPPqbomtgfVhN_query=qCompressed(1.0,"&295$eJx9kstyozAQRX+mZzkpi5ftJQaRMLExaUHsrCgecqwagwjINbG/PgI8j9RUZalu3dunr/RtZcPTmXeXjcMKKE68qXgVdLJ2iTfb2IwYUIk+rwvxes6VkI2fq9wlG+P/TnJpOSMmbDG8DyN3nfk0ppFPI++FLUF24lU0+al3jdE4B94ooS6DapUD/XNgFlD/nmqao+iV7KbiAjykbhJuI92QLe/GkWG1MiCsXMIIuXMgWNcWXafbuYXxgWM2+yU6vm319LdhxdGoAvZIE+8ho1ESJi+MQ/+Tq/I4AYQVK7XR9TG1H9LnPl3uSCGVkvXAjDY6OMcFLrHAEivk7Dsx7yw48YP62/TKiWcJgb29Xvbxk//j3awbks1kS99Vd644ljoAtqNxkt2WvUUfNkpOCSEZYkYDTbRcgmSGtjfX4QSuR28UZP6Pz1DXOueTztK6L9BNULJFYnxxxQb9cMdhPXIY2mwOomcq71Tym0C/jRuP80dEB54pJnT/OY0FBG/5Yieu+z5lfhqXGZFtIE4nrrRFCau1/ivZpPwAJ+/Ocw==",id);
                        skConstraint(sketch, "kyhMEDcwRhLP", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qOPPqbomtgfVhN_query]), "localSecond" : "7mggQbOOBRGC", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.4382501017804629, "labelDistance" : 0.03233080391491079 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFUwOqSjzyOZhjO5_1);
                    skSolve(sketch);
                }
            };
        try(features.FUwOqSjzyOZhjO5_1(id));
        features.FxuID9XXs0P63Mo_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var TOizocujELEbiC_query;
                    TOizocujELEbiC_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R4R5R6R7R8RaRbRcRdSc$2Aic2pqAldelC0M5R4R5R6R7R8RaRbRcRdSc$3HM0QDjYHdIaR4C6S4$BODYR6R7R8CbA1S11.9$FmBiOGmuJcPKleO_1opRevolveRbSa$SWEPT_BODY",id);
                    var BrOEgJMLNDkgDo_query;
                    BrOEgJMLNDkgDo_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Linear pattern 1" }
                    linearPattern(context, id + "FxuID9XXs0P63Mo_2", { "patternType" : PatternType.PART, "operationType" : NewBodyOperationType.NEW, "entities" : qUnion([TOizocujELEbiC_query]), "faces" : qUnion([]), "instanceFunction" : try(featureList({})), "directionOne" : qUnion([BrOEgJMLNDkgDo_query]), "distance" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "instanceCount" : { 'value' : try(roundWithinTolerance(12)), 'expression' : "12" }.value, "oppositeDirection" : false, "isCentered" : true, "hasSecondDir" : false, "directionTwo" : qUnion([]), "distanceTwo" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "instanceCountTwo" : { 'value' : try(roundWithinTolerance(1)), 'expression' : "1" }.value, "oppositeDirectionTwo" : false, "isCenteredTwo" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "fullFeaturePattern" : false, "skipInstances" : false, "skippedInstances" : [], "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FxuID9XXs0P63Mo_2(id));
        features.FzZmdTQTH7U8N0C_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var uKWZlCSAJfMous_query;
                    uKWZlCSAJfMous_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R4R5R6R7R8RaRbRcRdSc$2Aic2pqAldelC0M5R4R5R6R7R8RaRbRcRdSc$3HM0QDjYHdIaR4C6S4$BODYR6R7R8CbA1S11.9$FmBiOGmuJcPKleO_1opRevolveRbSa$SWEPT_BODY",id);
                    var EjVgNUJMJKuFUv_query;
                    EjVgNUJMJKuFUv_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS3$-11R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var OluRckpmrsGPBo_query;
                    OluRckpmrsGPBo_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS3$-10R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var tOsknRAXwUJkFe_query;
                    tOsknRAXwUJkFe_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-9R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var kzGrkOiWJKbDUr_query;
                    kzGrkOiWJKbDUr_query=qCompressed(1.0,"&1f8$eJx1kFtPwzAMhf+MeQQtLR3bYy9ZF0YvJJWgT1XWWBBom9Kmg/17uk1CQohH2+d8PvZV4MHjhMMxWYo9KBz0AdVmMG24SDxBHFB6lO1ev0zSatNF0kqfJM7fSXHsURAXMs5ilvoPVURzmkY0DUuxBjPoF93JZvTdM1gCdlbb48kVSKA/hbgFGsV0zvKqR2uGS3MFIad+wbJ0Hpgeh/NKpgIHmPKJIORmCZvpXvr5yo3jJpX7uCKfesCsn7d/nA48gxSIHS3CbUXTghWlQBjf0davlwBMiRo8vVPctLGKj/SUlXt8ye/4iq/5ntdccZxFjq9rp//wG4XNvyJ3myweo7dyq5jkXng33xZkUXnRhfUl9xo2baCzuJ3u63zXYFYR03M8mOaAvJ4fJZ5oXlRno8fJ6uSe2bobrexqTGWLwoHr38SviUXr5+dxkS/dxFSO6XNpLQ7dTLyFMMvLb5WMo7s=",id);
                    var gFWRdKIPlSHCAu_query;
                    gFWRdKIPlSHCAu_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-7R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var nXxnwMCtEzDksF_query;
                    nXxnwMCtEzDksF_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-6R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var lDFsPniWnkDoXA_query;
                    lDFsPniWnkDoXA_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-5R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var yGfYTnKlxFNAzi_query;
                    yGfYTnKlxFNAzi_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-4R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var AyFKWUSNBGPEFJ_query;
                    AyFKWUSNBGPEFJ_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-3R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var KdDFkYPNvCymAr_query;
                    KdDFkYPNvCymAr_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-2R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var ztucewOLEyYIOT_query;
                    ztucewOLEyYIOT_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS2$-1R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var wCWWkhhWGwFRsQ_query;
                    wCWWkhhWGwFRsQ_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$1R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var JxamGyYMXSCTvH_query;
                    JxamGyYMXSCTvH_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$2R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var kaVjYTnQrJFMQt_query;
                    kaVjYTnQrJFMQt_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$3R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var xKqkLXqheCIYMx_query;
                    xKqkLXqheCIYMx_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$4R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var mpQUdytxyxuRMz_query;
                    mpQUdytxyxuRMz_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$5R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var UYpEyIigjRPhyh_query;
                    UYpEyIigjRPhyh_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$6R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var zxsHTKcNDFlhAp_query;
                    zxsHTKcNDFlhAp_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$7R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var ZQLndoJAlHJYcC_query;
                    ZQLndoJAlHJYcC_query=qCompressed(1.0,"&1f7$eJx1kMtOwzAQRX9m2KI6IaVd5uGmpuSBHYlmFbmx1RqSOCROoX+Pm0pICLGcmXvP3Jm7wIOXSQ6XZMkOIOSgzlJsBt2Gi8RjyAGhRt4e1HHiRuku4ob7KHH+TopLLxlyIaMkJqn/XEU4x2mE07Bka9CDOqqON6PvzmAOsjPKXK6ugAP+KdgD4CjGNstJjUYPt+YKQor9gmSpHeheDvNKIgIHiPARQ+h+CZvpifv5yo3jJuWHuEKfapBZb7d/XA+cQQLYDhfhtsJpQYqSSRjfpalPtwBEsBo8tRNUt7GIL/ialXp0SR/piq7pgdZUUGlFjq9qp//wGyGbf0XuNlm8RG/lVhBOvfDR3hZkUXnThfUt9xo2baCyuJ2e6nzXyKxCuqfyrJuzpLV9FHvFeVHNRo+i1dVt2aobDe9qmfLWvh1+A78mEq33+3GRL91EV47uc26MHDoLfIAwy8tv9+WjjQ==",id);
                    var urHQOdMffmtNON_query;
                    urHQOdMffmtNON_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FuJaAP83GGlNabG_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$5iKdRomGdGyEC0M5R5R6R7R8R9RbRcRdReSc$2Aic2pqAldelC0M5R5R6R7R8R9RbRcRdReSc$3HM0QDjYHdIaR5C7S4$BODYR7R8R9CcA1S11.9$FmBiOGmuJcPKleO_1opRevolveRcSa$SWEPT_BODYR5R18R7R8Sc$instanceNameS1$9R9CcA1S11.9$FxuID9XXs0P63Mo_2opPatternRcS4$COPY",id);
                    var UbfwjJRSptrmaq_query;
                    UbfwjJRSptrmaq_query=qCompressed(1.0,"&1f8$eJx1kFtPwzAMhf+MeUVLS8f22EvWhdELSSXWpyprLAi0TWnTwf493SYhIcSj7XM+H/sm8OBpwuGULMUBFA76iGozmDZcJJ4gDig9yvagXyZptekiaaVPEufvpDj1KIgLGWcxS/3HKqI5TSOahqVYgxn0i+5kM/ruBSwBO6vt6ewKJNCfQtwBjWI6Z3nVozXDtbmCkFO/YFk6D0yPw2UlU4EDTPlEEHK7hM30IP185cZxk8pDXJFPPWDWz9s/zgdeQArEjhbhtqJpwYpSIIzvaOvXawCmRA2e3ilu2ljFJ3rOyj2+5Pd8xdf8wGuuOM4ix9e103/4jcLmX5G7TRZP0Vu5VUxyL7yfbwuyqLzqwvqaew2bNtBZ3E4Pdb5rMKuI6TkeTXNEXs+PEs80L6qL0eNkdXbPbN2NVnY1prJF4QBZ/CJ+TSxa7/fjIl+6iakc0+fSWhy6mXgHYZaX35TQo7c=",id);
                    var SvebVPYOmJzZLo_query;
                    SvebVPYOmJzZLo_query=qCompressed(1.0,"&1f8$eJx1kFtPwzAMhf+MeUVLS8f22EvWhdELSSXWpyprLAi0TWnTwf493SYhIcSj7XM+H/sm8OBpwuGULMUBFA76iGozmDZcJJ4gDig9yvagXyZptekiaaVPEufvpDj1KIgLGWcxS/3HKqI5TSOahqVYgxn0i+5kM/ruBSwBO6vt6ewKJNCfQtwBjWI6Z3nVozXDtbmCkFO/YFk6D0yPw2UlU4EDTPlEEHK7hM30IP185cZxk8pDXJFPPWDWz9s/zgdeQArEjhbhtqJpwYpSIIzvaOvXawCmRA2e3ilu2ljFJ3rOyj2+5Pd8xdf8wGuuOM4ix9e103/4jcLmX5G7TRZP0Vu5VUxyL7yfbwuyqLzqwvqaew2bNtBZ3E4Pdb5rMKuI6TkeTXNEXs+PEs80L6qL0eNkdXbPbN2NVnY1prJF4QAhv4hfE4vW+/24yJduYirH9Lm0FoduJt5BmOXlN5UAo7g=",id);
                    var UJFSTbbKdTwHct_query;
                    UJFSTbbKdTwHct_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OOIEJWqQDdQ64kJEjVTIRTiVPz1BZnppTMed7/d7/Uyt+D9KqpmazFiQCZrnqfydOVaqsLlmttka/xHoqYUjIwgQG/p+fYmcWlIfZf6zp7NQFXyJAt+qW3TGbbEHEShpW66rzkH+jcwE6i7pCyFs6y1qvrlFBykduQFfguoUlQPSS+bG+BlNmGEDMaw2OQm3cTBxMTwKDAZ/shKBGWr/t3FeRBlwNY0clYJ9SMv2jMB9ZfQh3NvwMvYoSW6r2NrFX/U8WxHUqW1yjvPaKKFY5zgFDmmeMCMvRJjMAKtyie4CRdx1E8OLGi7OWs0nXEbfh64+/7ISftgM1hYwb35DN/dt9soL0gyVCW96eqaCUzbJtmOhlHSPf4CS5SOJQ==",id);
                    annotation { "Feature Name" : "Boolean 1" }
                    booleanBodies(context, id + "FzZmdTQTH7U8N0C_2", { "operationType" : BooleanOperationType.SUBTRACTION, "tools" : qUnion([uKWZlCSAJfMous_query, EjVgNUJMJKuFUv_query, OluRckpmrsGPBo_query, tOsknRAXwUJkFe_query, kzGrkOiWJKbDUr_query, gFWRdKIPlSHCAu_query, nXxnwMCtEzDksF_query, lDFsPniWnkDoXA_query, yGfYTnKlxFNAzi_query, AyFKWUSNBGPEFJ_query, KdDFkYPNvCymAr_query, ztucewOLEyYIOT_query, wCWWkhhWGwFRsQ_query, JxamGyYMXSCTvH_query, kaVjYTnQrJFMQt_query, xKqkLXqheCIYMx_query, mpQUdytxyxuRMz_query, UYpEyIigjRPhyh_query, zxsHTKcNDFlhAp_query, ZQLndoJAlHJYcC_query, urHQOdMffmtNON_query, UbfwjJRSptrmaq_query, SvebVPYOmJzZLo_query]), "targets" : qUnion([UJFSTbbKdTwHct_query]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FzZmdTQTH7U8N0C_2(id));
        features.FOdZjN6ZnuDTgBb_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFOdZjN6ZnuDTgBb_1 = { "YhK2JMnpFvE4" : [0.0, -0.005, 1.0, 0.0, 0.00835, -1.0, -4.407734429275151, 1.2661417756853577], "0xqcpJMVUvwT" : [0.0, -0.005, 1.0, 0.0, 0.0125, -1.0], "qVx6sYz3tbGK" : [1.0736046491858988E-5, 0.0031000000000000003, 1.0, 0.0, -0.0020386660255591843, 0.0020171939325754665], "OYamU6mN9Gdq" : [0.0, 0.014927404618089297, 1.0, 0.0, 0.012, -1.0, -1.7072745554080824, -1.4343180981817107], "oO2SkYWzJRYY.0.visualSharp" : [0.0020279299790673254, 0.0030999999999999995], "oO2SkYWzJRYY.0.filletArc" : [0.0019047691897342118, 0.0010575865106360028, 1.0, 0.0, 0.002, -1.0, 1.266141775685358, 1.7072745554080824], "AScMuMzyJBzY.0.visualSharp" : [-0.0020279299790673254, 0.0030999999999999995], "AScMuMzyJBzY.0.filletArc" : [-0.0019047691897342118, 0.0010575865106360028, 1.0, 0.0, 0.002, -1.0, 1.4343180981817107, 1.8754508779044354], "oO2SkYWzJRYY.0.visualSharp.coincidentB" : [-1.4009872602065738], "oO2SkYWzJRYY.0.visualSharp.coincident" : [1.3254772448329846], "oO2SkYWzJRYY.0.tangentA" : [1.2661417756853577, 1.2661417756853577], "oO2SkYWzJRYY.0.tangentB" : [-1.4343180981817107, 1.7072745554080824], "AScMuMzyJBzY.0.visualSharp.coincidentB" : [1.8161154087568085], "AScMuMzyJBzY.0.visualSharp.coincident" : [-1.7406053933832195], "AScMuMzyJBzY.0.tangentA" : [-1.7072745554080824, 1.434318098181711], "AScMuMzyJBzY.0.tangentB" : [1.8754508779044354, 1.8754508779044354] };
                    {
                        features.FDXivOjd1dpLFms = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var HgsNMnLDBlKSin_query;
                                    HgsNMnLDBlKSin_query=qCompressed(1.0,"&258$eJx9kV1TszAQhf/Mevk6DR+lvaQQFG0BN2D1iuEj2oxAENJ5bX+9gTp64YyXyZ7dfc7Zq40ND0c+nHZLVkLZ8K7mdTDI1iXeYmczYkAtxqItxeuxUEJ2fqEKl+yM35X01HNGTIgxvAkjd5v7NKGRTyPvma1BDuJVdEUzusY8uADeKaFOU9emAPr9YBZQ/4ZqmoMYlRwunyvwkLppGEe6IHs+zCvDemNAWLuEEXK9hGDbWnSbxY6FyQvHfPFfDDzu9fb3yeI8qAZ2T1PvNqdRGqbPjMP4xlV1uACENav0oPN9Zt9mj2O23pNSKiXbiRltXKKDK1xjiRXWyNk/Yl5b0PAX9VP0qgvPGgI7Pp+ekgf/7sNsO5IvZE8/1HCsOVY6ALanSZp/mf2KPuyUnKNfIpliRgNNtFwLyeIPBBOU7JEYf0hs0Ac4aEzP0QkHrkcnEXNAjEwVg0q1njiaSyftJvks+GVpBcF7sdqL89OYMT9LqpzIPhBNw9XsaLPVB58dfQIJTr23",id);
                                    annotation { "Feature Name" : "Edge point" }
                                    cPoint(context, id + "FDXivOjd1dpLFms", { "entities" : qUnion([HgsNMnLDBlKSin_query]), "parameter" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.FDXivOjd1dpLFms(id));
                        features.FgsPyHc4cbHKdS8 = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var LUBWyjYxARkbgf_query;
                                    LUBWyjYxARkbgf_query=qCompressed(1.0,"&258$eJx9kV1TszAQhf/Mevk6DR+lvaQQFG0BN2D1iuEj2oxAENJ5bX+9gTp64YyXyZ7dfc7Zq40ND0c+nHZLVkLZ8K7mdTDI1iXeYmczYkAtxqItxeuxUEJ2fqEKl+yM35X01HNGTIgxvAkjd5v7NKGRTyPvma1BDuJVdEUzusY8uADeKaFOU9emAPr9YBZQ/4ZqmoMYlRwunyvwkLppGEe6IHs+zCvDemNAWLuEEXK9hGDbWnSbxY6FyQvHfPFfDDzu9fb3yeI8qAZ2T1PvNqdRGqbPjMP4xlV1uACENav0oPN9Zt9mj2O23pNSKiXbiRltXKKDK1xjiRXWyNk/Yl5b0PAX9VP0qgvPGgI7Pp+ekgf/7sNsO5IvZE8/1HCsOVY6ALanSZp/mf2KPuyUnKNfIpliRgNNtFwLyeIPBBOU7JEYf0hs0Ac4aEzP0QkHrkcnEXNAjEwVg0q1njiaSyftJvks+GVpBcF7sdqL89OYMT9LqpzIPhBNw9XsaLPVB58dfQIJTr23",id);
                                    annotation { "Feature Name" : "Edge point" }
                                    cPoint(context, id + "FgsPyHc4cbHKdS8", { "entities" : qUnion([LUBWyjYxARkbgf_query]), "parameter" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.FgsPyHc4cbHKdS8(id));
                    }
                    var RgXheLnDJjJNrW_query;
                    RgXheLnDJjJNrW_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FOdZjN6ZnuDTgBb_1", { "sketchPlane" : qUnion([RgXheLnDJjJNrW_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skArc(sketch, "YhK2JMnpFvE4", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "0xqcpJMVUvwT", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "qVx6sYz3tbGK", { "construction" : true, "index" : "0" });
                    skArc(sketch, "OYamU6mN9Gdq", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "oO2SkYWzJRYY.0.visualSharp", { "construction" : false, "index" : "0" });
                    skArc(sketch, "oO2SkYWzJRYY.0.filletArc", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "AScMuMzyJBzY.0.visualSharp", { "construction" : false, "index" : "0" });
                    skArc(sketch, "AScMuMzyJBzY.0.filletArc", { "construction" : false, "index" : "0" });
                    {
                        var ppHJMQUWUVZudx_query;
                        ppHJMQUWUVZudx_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "YhK2JMnpFvE4.centerSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "0", "name" : "", "localFirst" : "YhK2JMnpFvE4.center", "externalSecond" : qUnion([ppHJMQUWUVZudx_query]) });
                    }
                    {
                        var HXqTVOfZBAAHJd_query;
                        HXqTVOfZBAAHJd_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1Sf.7$FDXivOjd1dpLFmspointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "eMS790NgGa5p", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([HXqTVOfZBAAHJd_query]), "localSecond" : "YhK2JMnpFvE4.center", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "alignment" : DimensionAlignment.ANTI_ALIGNED, "labelRatio" : 0.4119418621279799, "labelDistance" : 9.596928139217218E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "571hWWlKt2D0", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "YhK2JMnpFvE4", "length" : { 'value' : try(16.7 * millimeter), 'expression' : "16.7 mm" }.value, "labelRatio" : 1.18386563414621, "labelAngle" : 0.813879157765613 * radian });
                    }
                    {
                        skConstraint(sketch, "0xqcpJMVUvwT.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "0xqcpJMVUvwT.center", "localSecond" : "YhK2JMnpFvE4.center" });
                    }
                    {
                        skConstraint(sketch, "mDSqpoBgBMW1", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "0xqcpJMVUvwT", "length" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "labelRatio" : 1.183822766230399, "labelAngle" : 0.6913675845163567 * radian });
                    }
                    {
                        skConstraint(sketch, "qVx6sYz3tbGK.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "qVx6sYz3tbGK" });
                    }
                    {
                        var neeIhgMbchimcb_query;
                        neeIhgMbchimcb_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1Sf.7$FgsPyHc4cbHKdS8pointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "GvSP8jP0Z3Qd", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([neeIhgMbchimcb_query]), "localSecond" : "qVx6sYz3tbGK", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3.1 * millimeter), 'expression' : "3.1 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.7108924038601527, "labelDistance" : -0.004049742128700018 * meter });
                    }
                    {
                        skConstraint(sketch, "ulEYF80A4TE7.0.coinc1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AScMuMzyJBzY.0.visualSharp", "localSecond" : "qVx6sYz3tbGK.start", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "ulEYF80A4TE7.0.coinc2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oO2SkYWzJRYY.0.visualSharp", "localSecond" : "qVx6sYz3tbGK.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oO2SkYWzJRYY.0.visualSharp", "localSecond" : "OYamU6mN9Gdq", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oO2SkYWzJRYY.0.visualSharp", "localSecond" : "YhK2JMnpFvE4", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oO2SkYWzJRYY.0.filletArc.start", "localSecond" : "YhK2JMnpFvE4.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oO2SkYWzJRYY.0.filletArc.end", "localSecond" : "OYamU6mN9Gdq.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "YhK2JMnpFvE4", "localSecond" : "oO2SkYWzJRYY.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "OYamU6mN9Gdq", "localSecond" : "oO2SkYWzJRYY.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oO2SkYWzJRYY.0.radius", { "constraintType" : ConstraintType.RADIUS, "index" : "0", "name" : "", "localFirst" : "oO2SkYWzJRYY.0.filletArc", "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "radiusDisplay" : RadiusDisplay.RADIAL, "labelRatio" : 0.3458070932757038, "labelAngle" : 1.3967942335083592 * radian, "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AScMuMzyJBzY.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AScMuMzyJBzY.0.visualSharp", "localSecond" : "YhK2JMnpFvE4", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AScMuMzyJBzY.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AScMuMzyJBzY.0.visualSharp", "localSecond" : "OYamU6mN9Gdq", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AScMuMzyJBzY.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AScMuMzyJBzY.0.filletArc.start", "localSecond" : "OYamU6mN9Gdq.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AScMuMzyJBzY.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "AScMuMzyJBzY.0.filletArc.end", "localSecond" : "YhK2JMnpFvE4.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AScMuMzyJBzY.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "OYamU6mN9Gdq", "localSecond" : "AScMuMzyJBzY.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AScMuMzyJBzY.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "YhK2JMnpFvE4", "localSecond" : "AScMuMzyJBzY.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "yJk5OpoWQiyy", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "AScMuMzyJBzY.0.filletArc", "localSecond" : "oO2SkYWzJRYY.0.filletArc" });
                    }
                    {
                        skConstraint(sketch, "6YcZanX8sATn", { "constraintType" : ConstraintType.RADIUS, "index" : "0", "name" : "", "localFirst" : "OYamU6mN9Gdq", "length" : { 'value' : try(12 * millimeter), 'expression' : "12 mm" }.value, "labelRatio" : 0.8656293768129519, "labelAngle" : -1.6186826962685672 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFOdZjN6ZnuDTgBb_1);
                    skSolve(sketch);
                }
            };
        try(features.FOdZjN6ZnuDTgBb_1(id));
        features.FXuLqusZBO3B3c7_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var JbaDPYUgKymZPh_query;
                    JbaDPYUgKymZPh_query = qSketchRegion(id + "FOdZjN6ZnuDTgBb_1", true);
                    var RsTJKzXkHFGHon_query;
                    RsTJKzXkHFGHon_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OOIEJWqQDdQ64kJEjVTIRTiVPz1BZnppTMed7/d7/Uyt+D9KqpmazFiQCZrnqfydOVaqsLlmttka/xHoqYUjIwgQG/p+fYmcWlIfZf6zp7NQFXyJAt+qW3TGbbEHEShpW66rzkH+jcwE6i7pCyFs6y1qvrlFBykduQFfguoUlQPSS+bG+BlNmGEDMaw2OQm3cTBxMTwKDAZ/shKBGWr/t3FeRBlwNY0clYJ9SMv2jMB9ZfQh3NvwMvYoSW6r2NrFX/U8WxHUqW1yjvPaKKFY5zgFDmmeMCMvRJjMAKtyie4CRdx1E8OLGi7OWs0nXEbfh64+/7ISftgM1hYwb35DN/dt9soL0gyVCW96eqaCUzbJtmOhlHSPf4CS5SOJQ==",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FXuLqusZBO3B3c7_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([JbaDPYUgKymZPh_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : true, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([RsTJKzXkHFGHon_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FXuLqusZBO3B3c7_1(id));
        return context;
    }, millimeter, {});
