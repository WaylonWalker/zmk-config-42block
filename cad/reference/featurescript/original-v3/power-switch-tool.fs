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
        features.FURcWnqiaiWcvgG_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                        features.FVUMJOvsDOrhlfI = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var zfWAnVHxgkrLxL_query;
                                    zfWAnVHxgkrLxL_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                                    annotation { "Feature Name" : "Mate connector" }
                                    mateConnector(context, id + "FVUMJOvsDOrhlfI", { "originType" : OriginCreationType.ON_ENTITY, "originQuery" : qUnion([zfWAnVHxgkrLxL_query]), "entityInferenceType" : EntityInferenceType.CENTROID, "secondaryOriginQuery" : qUnion([]), "originAdditionalQuery" : qUnion([]), "realign" : false, "primaryAxisQuery" : qUnion([]), "secondaryAxisQuery" : qUnion([]), "transform" : true, "translationX" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationY" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "translationZ" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "rotationType" : RotationType.ABOUT_X, "rotation" : { 'value' : try(180 * degree), 'expression' : "180 deg" }.value, "allowOwnerEntity" : false, "requireOwnerPart" : false, "ownerPart" : qUnion([]), "specifyNormal" : false, "nx" : { 'value' : try(0), 'expression' : "0" }.value, "ny" : { 'value' : try(0), 'expression' : "0" }.value, "nz" : { 'value' : try(0), 'expression' : "0" }.value, "flipPrimary" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "isForSubFeature" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                                }
                            };
                        try(features.FVUMJOvsDOrhlfI(id));
                    }
                    var QQPnvvpPsnBknD_query;
                    QQPnvvpPsnBknD_query = qUnion([ qEverything(EntityType.BODY)]);
                    var sNpLAQcyaLcgOF_query;
                    sNpLAQcyaLcgOF_query = qBodyType(qCreatedBy(id + "FVUMJOvsDOrhlfI", EntityType.BODY), BodyType.MATE_CONNECTOR);
                    annotation { "Feature Name" : "Derived 1" }
                    importDerived(context, id + "FURcWnqiaiWcvgG_1", { "newUI" : true, "partStudio" : { "buildFunction" : ec3a487da81a6261b06ddd47b::m6806766b7d3bb63c3bc2ff58::build, "configuration" : {}, "partQuery" : qUnion([QQPnvvpPsnBknD_query]) } as PartStudioData, "location" : qUnion([sNpLAQcyaLcgOF_query]), "placement" : DerivedPlacementType.AT_ORIGIN, "mateConnectorIndex" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "mateConnectorId" : { 'value' : try(0), 'expression' : "0" }.value, "mateConnectorIndexInFeature" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "includeMateConnectors" : true, "parts" : qUnion([]), "buildFunction" : function()
                                {
                                }, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FURcWnqiaiWcvgG_1(id));
        features.Fb83CsIebhQ97D8_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFb83CsIebhQ97D8_0 = { "my82NkERfFqr.bottom" : [-0.0020440421792110052, -0.003250000000000001, -1.0, -1.2246467991473532E-16, -0.008294042179211005, 0.0042059578207889955], "my82NkERfFqr.top" : [-3.061616997868294E-20, 0.0032500000000000007, -1.0, -1.2246467991473532E-16, -0.00625, 0.00625], "my82NkERfFqr.left" : [0.00625, -2.5000000000000255E-4, 6.123233995736767E-17, 1.0, -0.002999999999999998, 0.0035000000000000035], "my82NkERfFqr.right" : [-0.00625, -2.500000000000019E-4, 6.123233995736765E-17, 1.0, -0.0029999999999999996, 0.0035000000000000014], "my82NkERfFqr.middle" : [0.0, 0.0] };
                    {
                    }
                    var TmWzEHNTRQhNuJ_query;
                    TmWzEHNTRQhNuJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "Fb83CsIebhQ97D8_0", { "sketchPlane" : qUnion([TmWzEHNTRQhNuJ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "my82NkERfFqr.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "my82NkERfFqr.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "my82NkERfFqr.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "my82NkERfFqr.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "my82NkERfFqr.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "my82NkERfFqr.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "my82NkERfFqr.middle", "localEntity1" : "my82NkERfFqr.top.start", "localEntity2" : "my82NkERfFqr.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "my82NkERfFqr.middle", "localEntity1" : "my82NkERfFqr.top.end", "localEntity2" : "my82NkERfFqr.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.top", "localSecond" : "my82NkERfFqr.left" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.bottom", "localSecond" : "my82NkERfFqr.top" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.left", "localSecond" : "my82NkERfFqr.right" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.top" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.bottom.start", "localSecond" : "my82NkERfFqr.left.start" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.bottom.end", "localSecond" : "my82NkERfFqr.right.start" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.top.start", "localSecond" : "my82NkERfFqr.left.end" });
                    }
                    {
                        skConstraint(sketch, "my82NkERfFqr.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.top.end", "localSecond" : "my82NkERfFqr.right.end" });
                    }
                    {
                        var zhdzBwfGsnLgPp_query;
                        zhdzBwfGsnLgPp_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "my82NkERfFqr.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.middle", "externalSecond" : qUnion([zhdzBwfGsnLgPp_query]) });
                    }
                    {
                        skConstraint(sketch, "8dLIFcdV83MZ", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.35882943570155956, "labelDistance" : 0.03450292004634877 * meter });
                    }
                    {
                        skConstraint(sketch, "zebac5KRYht8", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "my82NkERfFqr.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(12.5 * millimeter), 'expression' : "12.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -2.353975004462588, "labelDistance" : -0.027715131799698898 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFb83CsIebhQ97D8_0);
                    skSolve(sketch);
                }
            };
        try(features.Fb83CsIebhQ97D8_0(id));
        features.FroGw9HMSAEtRSF_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RkxskmhWilQUSy_query;
                    RkxskmhWilQUSy_query = qSketchRegion(id + "Fb83CsIebhQ97D8_0", true);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "FroGw9HMSAEtRSF_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([RkxskmhWilQUSy_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(14.5 * millimeter), 'expression' : "14.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FroGw9HMSAEtRSF_0(id));
        features.FrSo0GVkoQJpBTJ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFrSo0GVkoQJpBTJ_1 = { "1PaIW54Thnr5.bottom" : [1.458930544555197E-4, -0.0020500000000000006, -1.0, -1.2246467991473532E-16, -0.00425410694554448, 0.004545893054455519], "1PaIW54Thnr5.top" : [-9.117485200767016E-21, 0.00205, -1.0, -1.2246467991473532E-16, -0.004399999999999999, 0.004399999999999999], "1PaIW54Thnr5.left" : [0.004399999999999999, -7.444991655647903E-5, 6.123233995736762E-17, 1.0, -0.001975550083443521, 0.0021244499165564788], "1PaIW54Thnr5.right" : [-0.004399999999999999, -7.444991655647849E-5, 6.123233995736765E-17, 1.0, -0.0019755500834435225, 0.0021244499165564775], "1PaIW54Thnr5.middle" : [0.0, 0.0] };
                    {
                    }
                    var hIIotStjiXBqJs_query;
                    hIIotStjiXBqJs_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FrSo0GVkoQJpBTJ_1", { "sketchPlane" : qUnion([hIIotStjiXBqJs_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "1PaIW54Thnr5.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1PaIW54Thnr5.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1PaIW54Thnr5.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "1PaIW54Thnr5.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "1PaIW54Thnr5.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "1PaIW54Thnr5.middle", "localEntity1" : "1PaIW54Thnr5.top.start", "localEntity2" : "1PaIW54Thnr5.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "1PaIW54Thnr5.middle", "localEntity1" : "1PaIW54Thnr5.top.end", "localEntity2" : "1PaIW54Thnr5.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.top", "localSecond" : "1PaIW54Thnr5.left" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.bottom", "localSecond" : "1PaIW54Thnr5.top" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.left", "localSecond" : "1PaIW54Thnr5.right" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.top" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.bottom.start", "localSecond" : "1PaIW54Thnr5.left.start" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.bottom.end", "localSecond" : "1PaIW54Thnr5.right.start" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.top.start", "localSecond" : "1PaIW54Thnr5.left.end" });
                    }
                    {
                        skConstraint(sketch, "1PaIW54Thnr5.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.top.end", "localSecond" : "1PaIW54Thnr5.right.end" });
                    }
                    {
                        var NVRGeNDAzCjiaL_query;
                        NVRGeNDAzCjiaL_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "1PaIW54Thnr5.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.middle", "externalSecond" : qUnion([NVRGeNDAzCjiaL_query]) });
                    }
                    {
                        skConstraint(sketch, "TATZxG15WGGD", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.1 * millimeter), 'expression' : "4.1 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.8275108389315967, "labelDistance" : 0.007706863339990377 * meter });
                    }
                    {
                        skConstraint(sketch, "tZeTdGsXR12M", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "1PaIW54Thnr5.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(8.8 * millimeter), 'expression' : "8.8 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.17552826807724586, "labelDistance" : 0.005040240241214633 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFrSo0GVkoQJpBTJ_1);
                    skSolve(sketch);
                }
            };
        try(features.FrSo0GVkoQJpBTJ_1(id));
        features.FfAlSWPiKhwsUG5_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var JXWSvUFnLxgoZY_query;
                    JXWSvUFnLxgoZY_query = qSketchRegion(id + "FrSo0GVkoQJpBTJ_1", true);
                    var cIzuQufFDczLNz_query;
                    cIzuQufFDczLNz_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "FfAlSWPiKhwsUG5_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([JXWSvUFnLxgoZY_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([cIzuQufFDczLNz_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FfAlSWPiKhwsUG5_1(id));
        features.Fc61bY8sJC4AMuu_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFc61bY8sJC4AMuu_1 = { "9dn0X14a5bNU.bottom" : [0.0012441518205084522, -0.0012500000000000011, -1.0, -1.2246467991473532E-16, -0.0012558481794915474, 0.0037441518205084527], "9dn0X14a5bNU.top" : [0.0, 0.00125, -1.0, 0.0, -0.0024999999999999996, 0.0025000000000000005], "9dn0X14a5bNU.left" : [0.0024999999999999996, -1.952280105903424E-18, 6.123233995736765E-17, 1.0, -0.0012499999999999992, 0.0012500000000000013], "9dn0X14a5bNU.right" : [-0.0025000000000000005, -1.646118406116586E-18, 6.123233995736765E-17, 1.0, -0.00125, 0.0012500000000000005], "9dn0X14a5bNU.middle" : [0.0, 0.0] };
                    {
                    }
                    var cWGkIieRRlmTYe_query;
                    cWGkIieRRlmTYe_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "Fc61bY8sJC4AMuu_1", { "sketchPlane" : qUnion([cWGkIieRRlmTYe_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "9dn0X14a5bNU.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "9dn0X14a5bNU.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "9dn0X14a5bNU.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "9dn0X14a5bNU.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "9dn0X14a5bNU.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "9dn0X14a5bNU.middle", "localEntity1" : "9dn0X14a5bNU.top.start", "localEntity2" : "9dn0X14a5bNU.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "9dn0X14a5bNU.middle", "localEntity1" : "9dn0X14a5bNU.top.end", "localEntity2" : "9dn0X14a5bNU.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.top", "localSecond" : "9dn0X14a5bNU.left" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.bottom", "localSecond" : "9dn0X14a5bNU.top" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.left", "localSecond" : "9dn0X14a5bNU.right" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.top" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.bottom.start", "localSecond" : "9dn0X14a5bNU.left.start" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.bottom.end", "localSecond" : "9dn0X14a5bNU.right.start" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.top.start", "localSecond" : "9dn0X14a5bNU.left.end" });
                    }
                    {
                        skConstraint(sketch, "9dn0X14a5bNU.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.top.end", "localSecond" : "9dn0X14a5bNU.right.end" });
                    }
                    {
                        var BpdUruxUADkXdO_query;
                        BpdUruxUADkXdO_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "9dn0X14a5bNU.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.middle", "externalSecond" : qUnion([BpdUruxUADkXdO_query]) });
                    }
                    {
                        skConstraint(sketch, "tnLGHZlUOyX5", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.37876521525973167, "labelDistance" : 0.010532343954685313 * meter });
                    }
                    {
                        skConstraint(sketch, "Khf8POiKW9Gm", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "9dn0X14a5bNU.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.30436563384915116, "labelDistance" : 0.005755277592254447 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFc61bY8sJC4AMuu_1);
                    skSolve(sketch);
                }
            };
        try(features.Fc61bY8sJC4AMuu_1(id));
        features.FjmC7Ni5G6QRsgo_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var WTHvqzHwNEjPZv_query;
                    WTHvqzHwNEjPZv_query = qSketchRegion(id + "Fc61bY8sJC4AMuu_1", true);
                    var rtNAkxkxgwBfxD_query;
                    rtNAkxkxgwBfxD_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FjmC7Ni5G6QRsgo_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([WTHvqzHwNEjPZv_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([rtNAkxkxgwBfxD_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FjmC7Ni5G6QRsgo_1(id));
        features.FIZ09kYTSfvVAGA_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFIZ09kYTSfvVAGA_1 = { "3VvNm3Z7Juqw.bottom" : [-4.3073558076045835E-4, -0.0022000000000000006, -1.0, -1.2246467991473535E-16, -0.0050307355807604585, 0.004169264419239541], "3VvNm3Z7Juqw.top" : [-1.8369701987210073E-20, 0.0022000000000000006, -1.0, -1.2246467991473532E-16, -0.0046, 0.0046], "3VvNm3Z7Juqw.left" : [0.0046, -1.5000000000000202E-4, 6.123233995736762E-17, 1.0, -0.002049999999999998, 0.002350000000000003], "3VvNm3Z7Juqw.right" : [-0.0046, -1.5000000000000148E-4, 6.123233995736762E-17, 1.0, -0.0020499999999999997, 0.0023500000000000014], "3VvNm3Z7Juqw.middle" : [0.0, 0.0] };
                    {
                    }
                    var RyAKBTjomaoZSf_query;
                    RyAKBTjomaoZSf_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "FIZ09kYTSfvVAGA_1", { "sketchPlane" : qUnion([RyAKBTjomaoZSf_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "3VvNm3Z7Juqw.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "3VvNm3Z7Juqw.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "3VvNm3Z7Juqw.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "3VvNm3Z7Juqw.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "3VvNm3Z7Juqw.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "3VvNm3Z7Juqw.middle", "localEntity1" : "3VvNm3Z7Juqw.top.start", "localEntity2" : "3VvNm3Z7Juqw.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "3VvNm3Z7Juqw.middle", "localEntity1" : "3VvNm3Z7Juqw.top.end", "localEntity2" : "3VvNm3Z7Juqw.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.top", "localSecond" : "3VvNm3Z7Juqw.left" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.bottom", "localSecond" : "3VvNm3Z7Juqw.top" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.left", "localSecond" : "3VvNm3Z7Juqw.right" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.top" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.bottom.start", "localSecond" : "3VvNm3Z7Juqw.left.start" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.bottom.end", "localSecond" : "3VvNm3Z7Juqw.right.start" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.top.start", "localSecond" : "3VvNm3Z7Juqw.left.end" });
                    }
                    {
                        skConstraint(sketch, "3VvNm3Z7Juqw.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.top.end", "localSecond" : "3VvNm3Z7Juqw.right.end" });
                    }
                    {
                        var YIxuNgBtJtgPzC_query;
                        YIxuNgBtJtgPzC_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "3VvNm3Z7Juqw.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.middle", "externalSecond" : qUnion([YIxuNgBtJtgPzC_query]) });
                    }
                    {
                        skConstraint(sketch, "rmybNQ0sc8vq", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.4 * millimeter), 'expression' : "4.4 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.44794886083831137, "labelDistance" : 0.0037512810671022044 * meter });
                    }
                    {
                        skConstraint(sketch, "OrK7rgzcd9n2", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "3VvNm3Z7Juqw.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(9.2 * millimeter), 'expression' : "9.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.40988194880212203, "labelDistance" : -0.004096964260971014 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFIZ09kYTSfvVAGA_1);
                    skSolve(sketch);
                }
            };
        try(features.FIZ09kYTSfvVAGA_1(id));
        features.FlMZZYGNsgrDHRy_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var chpdiMNhlhKKYL_query;
                    chpdiMNhlhKKYL_query = qSketchRegion(id + "FIZ09kYTSfvVAGA_1", true);
                    var cirwPcDEYvQtXz_query;
                    cirwPcDEYvQtXz_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FlMZZYGNsgrDHRy_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([chpdiMNhlhKKYL_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([cirwPcDEYvQtXz_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FlMZZYGNsgrDHRy_1(id));
        features.FWzwh2IEVAFuelL_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var arhKnGaJIYxMKC_query;
                    arhKnGaJIYxMKC_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc61bY8sJC4AMuu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$9dn0X14a5bNUtopC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FjmC7Ni5G6QRsgo_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var yEwkdCuBujUoov_query;
                    yEwkdCuBujUoov_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc61bY8sJC4AMuu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9dn0X14a5bNUbottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FjmC7Ni5G6QRsgo_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var ZyLbBuvaMMVUny_query;
                    ZyLbBuvaMMVUny_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc61bY8sJC4AMuu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$9dn0X14a5bNUtopC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FjmC7Ni5G6QRsgo_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var cNuUOVnRxcdbYr_query;
                    cNuUOVnRxcdbYr_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fc61bY8sJC4AMuu_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9dn0X14a5bNUbottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FjmC7Ni5G6QRsgo_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FWzwh2IEVAFuelL_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([arhKnGaJIYxMKC_query, yEwkdCuBujUoov_query, ZyLbBuvaMMVUny_query, cNuUOVnRxcdbYr_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1.25 * millimeter), 'expression' : "1.25 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(1.25 * millimeter), 'expression' : "1.25 mm" }.value });
                }
            };
        try(features.FWzwh2IEVAFuelL_1(id));
        features.FSPvRaoQ13qde8l_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var llmEIAUPZNUBWG_query;
                    llmEIAUPZNUBWG_query=qCompressed(1.0,"&45c$eJyVU1tzojAY/TPZRx3DTXmMGCi2ok2orr4wQYKyRUIh1rq/fgPUrWtnnNkHZpLvlnPOd/gxNsHzkVfnmUVjEOe8SHjiVuKAoDOYmSqW8Cp772JtBGogyWp2iLPdkclMFBMmGYIz7XsmPJecQh3Mie/5AXqKJniBgwkOnDW1gaiyXVawvEZaO5gBXshMnpuuMQP474UaAE88rLDss1qKqguOgEMwCv15oBKi5FX7pJ+MNeAnCFII+xZwtxaM16N66hhodjxG8JRVfF6q198a0u2gBNBHHDoPEQ5CP1xTDupXLrf7DoCf0K0aZCfF4Cc0mBkHL7GQshODWGRIRsQmjGxJQjhJaQ8afRMoanv5lXU+AdnA/XVwhkFmetYzqXcigqLEH7I6JpwkSgG6woswatjeNPeg3R+q/liInLNClOPuoLoM4MwX66/t+YUU7fYsArstku6mNVsiOjGIiYx/4V8A9lLgVlQMvOWreJ6W43AawU9i234PmgAumL8yjXBfVOaNApp2kUAz+jqQorxXYICcp/JeRQ8OAbGckSLoIgc3JXQIsppKVsnwCjNkwE1RTleL7HF/ql88swHdGAQtorZVcefXYmqJ6mo+DtSDMGkLlClSZfJQCVuj/1LM3wzs13VI0/cl8tCNYvryPTjom+H0+Ha6oauzC11d0dUscD8/up9v5boQ1dJbhfLZZrP2gnpXTR7IuQWpa9ei6PaVKNQEM0y+2VANGwF39fu013y8RO6R50+Nh90sz7lsLTx+Ur94a+E/4gZSZw==",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FSPvRaoQ13qde8l_1", { "entities" : qUnion([llmEIAUPZNUBWG_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FSPvRaoQ13qde8l_1(id));
        features.F3YdGAWSkZCWSYp_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var RWBsBpoOLVmDPX_query;
                    RWBsBpoOLVmDPX_query=qCompressed(1.0,"&207$eJx9UE1zgjAU/DOvxzpGROQYIShtRZswzuCFCSRqxo/QEG39940w00tnvOVl3+6+3ZeZD59Xae5Ln1UgpFE3KRKjz9FwOWFoBEK1/Fyp/ZVbpS8xtxyj5eg/kt8byZAHK5rO0wx/lDFZkywmWVSwELRRe3XhpxaPnbDPOMiLVfb+YM04kL+BjYHEc+JuOajWatN/TiGiBOfpKnOAbqTpLFMxG0EqMGIIDSaQpNtheCxytrtt8ByX6FsZuWqc+9cjYCckgL2TPFqUJMvTvGAS2qO09aE/IBWsdkLe5padvW3wdv36rrS1XRk+9emEBnRKQ1rRmgoq2SvyBh5Y3TzBx3CSO/tkwQfXzcFSPwpc+ARH5LHEAlAts9zYhIZR3WcMITktt9tinrV7Ey/ovUS6IT/WXIWk9aMlvC47BZ8i3nt13FckB4GjV1qfJL/oZtY/HGkM0Wpd/AKzzqdU",id);
                    var BsuOUpXKWeUdZc_query;
                    BsuOUpXKWeUdZc_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$1PaIW54Thnr5rightR5C7S4$FACER7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var yRZNqvIZKkdErY_query;
                    yRZNqvIZKkdErY_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1PaIW54Thnr5topR5C7S4$FACER7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var kfJatVlzpvfbDM_query;
                    kfJatVlzpvfbDM_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$1PaIW54Thnr5leftR5C7S4$FACER7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var jtYczbbjrsJeEd_query;
                    jtYczbbjrsJeEd_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1PaIW54Thnr5bottomR5C7S4$FACER7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Draft 1" }
                    draft(context, id + "F3YdGAWSkZCWSYp_1", { "draftFeatureType" : DraftFeatureType.NEUTRAL_PLANE, "neutralPlane" : qUnion([RWBsBpoOLVmDPX_query]), "draftFaces" : qUnion([BsuOUpXKWeUdZc_query, yRZNqvIZKkdErY_query, kfJatVlzpvfbDM_query, jtYczbbjrsJeEd_query]), "pullDirectionEntity" : qUnion([]), "partingEdges" : qUnion([]), "hintFaces" : qUnion([]), "partingLineSides" : PartingLineSides.ONE_SIDED, "alongPull" : true, "angle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "pullDirection" : true, "secondAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondPullDirection" : true, "tangentPropagation" : true, "referenceEdgePropagation" : true, "reFillet" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F3YdGAWSkZCWSYp_1(id));
        features.FxaOVAv0mCXVUvM_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var tWkycZrokhELjZ_query;
                    tWkycZrokhELjZ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FIZ09kYTSfvVAGA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$3VvNm3Z7JuqwtopC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FlMZZYGNsgrDHRy_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var xlOvIgCiqUMwUO_query;
                    xlOvIgCiqUMwUO_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FIZ09kYTSfvVAGA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$3VvNm3Z7JuqwtopC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FlMZZYGNsgrDHRy_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var kidMluoAdYeNwT_query;
                    kidMluoAdYeNwT_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FIZ09kYTSfvVAGA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$3VvNm3Z7JuqwbottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FlMZZYGNsgrDHRy_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var AeGRklTfLyAsmO_query;
                    AeGRklTfLyAsmO_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FIZ09kYTSfvVAGA_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$3VvNm3Z7JuqwbottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FlMZZYGNsgrDHRy_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var SDVTNbQKCsngob_query;
                    SDVTNbQKCsngob_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1PaIW54Thnr5topC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var VtYmPYmcpEMJwg_query;
                    VtYmPYmcpEMJwg_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1PaIW54Thnr5topC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var HnchDnFuFkvDZO_query;
                    HnchDnFuFkvDZO_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1PaIW54Thnr5bottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var UGoaigmgQgkfRd_query;
                    UGoaigmgQgkfRd_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FrSo0GVkoQJpBTJ_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1PaIW54Thnr5bottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FfAlSWPiKhwsUG5_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "FxaOVAv0mCXVUvM_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([tWkycZrokhELjZ_query, xlOvIgCiqUMwUO_query, kidMluoAdYeNwT_query, AeGRklTfLyAsmO_query, SDVTNbQKCsngob_query, VtYmPYmcpEMJwg_query, HnchDnFuFkvDZO_query, UGoaigmgQgkfRd_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FxaOVAv0mCXVUvM_1(id));
        features.Fxe16HlW6jWhkqv_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VHMkERscNsuPcy_query;
                    VHMkERscNsuPcy_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fb83CsIebhQ97D8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$my82NkERfFqrbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FroGw9HMSAEtRSF_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var asoqpZreYlNrEs_query;
                    asoqpZreYlNrEs_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fb83CsIebhQ97D8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$my82NkERfFqrbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FroGw9HMSAEtRSF_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var LHKQyEPOGchEky_query;
                    LHKQyEPOGchEky_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fb83CsIebhQ97D8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$my82NkERfFqrtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FroGw9HMSAEtRSF_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var zIwNDobUENnsrh_query;
                    zIwNDobUENnsrh_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fb83CsIebhQ97D8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$my82NkERfFqrtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FroGw9HMSAEtRSF_0opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "Fxe16HlW6jWhkqv_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([VHMkERscNsuPcy_query, asoqpZreYlNrEs_query, LHKQyEPOGchEky_query, zIwNDobUENnsrh_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.Fxe16HlW6jWhkqv_1(id));
        features.F0tmpXcXxqR6c0y_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF0tmpXcXxqR6c0y_1 = { "5zbbrO2f7Dqc.bottom" : [-1.389031078461317E-4, 0.0050999999999999995, 1.0, 0.0, -0.007961096892153866, 0.008238903107846134], "5zbbrO2f7Dqc.top" : [6.561094839380329E-34, -0.0051, 1.0, 0.0, -0.008100000000000001, 0.0081], "5zbbrO2f7Dqc.left" : [-0.0081, -0.0011000000000000046, -1.8369701987210297E-16, -1.0, -0.006200000000000004, 0.003999999999999996], "5zbbrO2f7Dqc.right" : [0.0081, -0.0011000000000000074, -1.8369701987210297E-16, -1.0, -0.006200000000000008, 0.003999999999999993], "5zbbrO2f7Dqc.middle" : [0.0, 0.0], "qqZKHCyovWeZ.bottom" : [3.405211282697961E-4, 0.0025000000000000014, -1.0, 0.0, -0.0046594788717302035, 0.005340521128269796], "qqZKHCyovWeZ.top" : [0.0, -0.0025000000000000005, -1.0, 0.0, -0.005000000000000001, 0.004999999999999999], "qqZKHCyovWeZ.left" : [0.005, -2.1146898851491167E-5, 1.8369701987210297E-16, -1.0, -0.0025211468988514925, 0.0024788531011485093], "qqZKHCyovWeZ.right" : [-0.004999999999999999, -2.1146898851491167E-5, 1.8369701987210297E-16, -1.0, -0.0025211468988514925, 0.0024788531011485093], "qqZKHCyovWeZ.middle" : [0.0, 0.0] };
                    {
                    }
                    var JOXCsrxhWZEGUB_query;
                    JOXCsrxhWZEGUB_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "F0tmpXcXxqR6c0y_1", { "sketchPlane" : qUnion([JOXCsrxhWZEGUB_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "5zbbrO2f7Dqc.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "5zbbrO2f7Dqc.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "5zbbrO2f7Dqc.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "5zbbrO2f7Dqc.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "5zbbrO2f7Dqc.middle", { "construction" : true, "index" : "0" });
                    skLineSegment(sketch, "qqZKHCyovWeZ.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "qqZKHCyovWeZ.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "qqZKHCyovWeZ.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "qqZKHCyovWeZ.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "qqZKHCyovWeZ.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "5zbbrO2f7Dqc.middle", "localEntity1" : "5zbbrO2f7Dqc.top.start", "localEntity2" : "5zbbrO2f7Dqc.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "5zbbrO2f7Dqc.middle", "localEntity1" : "5zbbrO2f7Dqc.top.end", "localEntity2" : "5zbbrO2f7Dqc.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.top", "localSecond" : "5zbbrO2f7Dqc.left" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.bottom", "localSecond" : "5zbbrO2f7Dqc.top" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.left", "localSecond" : "5zbbrO2f7Dqc.right" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.top" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.bottom.start", "localSecond" : "5zbbrO2f7Dqc.left.start" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.bottom.end", "localSecond" : "5zbbrO2f7Dqc.right.start" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.top.start", "localSecond" : "5zbbrO2f7Dqc.left.end" });
                    }
                    {
                        skConstraint(sketch, "5zbbrO2f7Dqc.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.top.end", "localSecond" : "5zbbrO2f7Dqc.right.end" });
                    }
                    {
                        var AYYiUfqoRBLzlR_query;
                        AYYiUfqoRBLzlR_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "5zbbrO2f7Dqc.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.middle", "externalSecond" : qUnion([AYYiUfqoRBLzlR_query]) });
                    }
                    {
                        skConstraint(sketch, "TAudNhL6Ujpy", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(10.2 * millimeter), 'expression' : "10.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4681206302744298, "labelDistance" : -0.005034104372521515 * meter });
                    }
                    {
                        skConstraint(sketch, "c4BNmhGi02f3", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "5zbbrO2f7Dqc.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(16.2 * millimeter), 'expression' : "16.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.8427138669498628, "labelDistance" : -0.005416252687115127 * meter });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "qqZKHCyovWeZ.middle", "localEntity1" : "qqZKHCyovWeZ.top.start", "localEntity2" : "qqZKHCyovWeZ.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "qqZKHCyovWeZ.middle", "localEntity1" : "qqZKHCyovWeZ.top.end", "localEntity2" : "qqZKHCyovWeZ.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.top", "localSecond" : "qqZKHCyovWeZ.left" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.bottom", "localSecond" : "qqZKHCyovWeZ.top" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.left", "localSecond" : "qqZKHCyovWeZ.right" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.top" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.bottom.start", "localSecond" : "qqZKHCyovWeZ.left.start" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.bottom.end", "localSecond" : "qqZKHCyovWeZ.right.start" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.top.start", "localSecond" : "qqZKHCyovWeZ.left.end" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.top.end", "localSecond" : "qqZKHCyovWeZ.right.end" });
                    }
                    {
                        skConstraint(sketch, "qqZKHCyovWeZ.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.middle", "localSecond" : "5zbbrO2f7Dqc.middle" });
                    }
                    {
                        skConstraint(sketch, "fai1XI33scmv", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5121041363178647, "labelDistance" : 0.003652579117850859 * meter });
                    }
                    {
                        skConstraint(sketch, "DHtzqlp5UNYH", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "qqZKHCyovWeZ.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.7099247651014857, "labelDistance" : 0.004755905050358018 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessF0tmpXcXxqR6c0y_1);
                    skSolve(sketch);
                }
            };
        try(features.F0tmpXcXxqR6c0y_1(id));
        features.FDh3MhLlB4WvfYb_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qjiZwczjoTXFeF_query;
                    qjiZwczjoTXFeF_query = qSketchRegion(id + "F0tmpXcXxqR6c0y_1", true);
                    var nqtvkUMSYzTgvz_query;
                    nqtvkUMSYzTgvz_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 5" }
                    extrude(context, id + "FDh3MhLlB4WvfYb_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([qjiZwczjoTXFeF_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([nqtvkUMSYzTgvz_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FDh3MhLlB4WvfYb_1(id));
        features.Fzf6V5fW9QrW2FO_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFzf6V5fW9QrW2FO_1 = { "2g97N91Q2nxP.bottom" : [-4.089275103971046E-4, -0.0046, 1.0, 0.0, -0.007191072489602894, 0.008008927510397104], "2g97N91Q2nxP.top" : [0.0, 0.0046, 1.0, 0.0, -0.007599999999999999, 0.007599999999999999], "2g97N91Q2nxP.left" : [-0.007599999999999999, -4.0657581468206416E-19, 6.123233995736766E-17, 1.0, -0.0046, 0.0046], "2g97N91Q2nxP.right" : [0.007599999999999999, -1.328147661294743E-18, 6.123233995736766E-17, 1.0, -0.004599999999999998, 0.004600000000000002], "2g97N91Q2nxP.middle" : [0.0, 0.0] };
                    {
                    }
                    var PkIerAHoZYWVcN_query;
                    PkIerAHoZYWVcN_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 13" }
                    var sketch = newSketch(context, id + "Fzf6V5fW9QrW2FO_1", { "sketchPlane" : qUnion([PkIerAHoZYWVcN_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "2g97N91Q2nxP.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "2g97N91Q2nxP.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "2g97N91Q2nxP.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "2g97N91Q2nxP.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "2g97N91Q2nxP.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "2g97N91Q2nxP.middle", "localEntity1" : "2g97N91Q2nxP.top.start", "localEntity2" : "2g97N91Q2nxP.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "2g97N91Q2nxP.middle", "localEntity1" : "2g97N91Q2nxP.top.end", "localEntity2" : "2g97N91Q2nxP.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.top", "localSecond" : "2g97N91Q2nxP.left" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.bottom", "localSecond" : "2g97N91Q2nxP.top" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.left", "localSecond" : "2g97N91Q2nxP.right" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.top" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.bottom.start", "localSecond" : "2g97N91Q2nxP.left.start" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.bottom.end", "localSecond" : "2g97N91Q2nxP.right.start" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.top.start", "localSecond" : "2g97N91Q2nxP.left.end" });
                    }
                    {
                        skConstraint(sketch, "2g97N91Q2nxP.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.top.end", "localSecond" : "2g97N91Q2nxP.right.end" });
                    }
                    {
                        var yourTgnbYQeRJk_query;
                        yourTgnbYQeRJk_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "2g97N91Q2nxP.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.middle", "externalSecond" : qUnion([yourTgnbYQeRJk_query]) });
                    }
                    {
                        skConstraint(sketch, "AdFbeRS1D6lO", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.bottom", "localSecond" : "2g97N91Q2nxP.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(9.2 * millimeter), 'expression' : "9.2 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5402415173434143, "labelDistance" : 0.00951646817646069 * meter });
                    }
                    {
                        skConstraint(sketch, "rh1dqROvpiLl", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "2g97N91Q2nxP.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(15.2 * millimeter), 'expression' : "15.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.36441124768010724, "labelDistance" : 0.0052363298836830725 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFzf6V5fW9QrW2FO_1);
                    skSolve(sketch);
                }
            };
        try(features.Fzf6V5fW9QrW2FO_1(id));
        features.F0xeLvvjCfKaKvH_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SiSRZQGGdWflSu_query;
                    SiSRZQGGdWflSu_query = qSketchRegion(id + "Fzf6V5fW9QrW2FO_1", true);
                    var pQUlnwEaJGjDsS_query;
                    pQUlnwEaJGjDsS_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 11" }
                    extrude(context, id + "F0xeLvvjCfKaKvH_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([SiSRZQGGdWflSu_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([pQUlnwEaJGjDsS_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F0xeLvvjCfKaKvH_1(id));
        features.FEh7wf7gcXHisKq_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VaxKzShhgulSLT_query;
                    VaxKzShhgulSLT_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fzf6V5fW9QrW2FO_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$2g97N91Q2nxPbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F0xeLvvjCfKaKvH_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var kYHeCasoYoddRa_query;
                    kYHeCasoYoddRa_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fzf6V5fW9QrW2FO_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$2g97N91Q2nxPtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$F0xeLvvjCfKaKvH_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var zTSuTJSYODhLSD_query;
                    zTSuTJSYODhLSD_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fzf6V5fW9QrW2FO_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$2g97N91Q2nxPtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F0xeLvvjCfKaKvH_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var vSSiLTEBNopsSd_query;
                    vSSiLTEBNopsSd_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fzf6V5fW9QrW2FO_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$2g97N91Q2nxPbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$F0xeLvvjCfKaKvH_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 6" }
                    fillet(context, id + "FEh7wf7gcXHisKq_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([VaxKzShhgulSLT_query, kYHeCasoYoddRa_query, zTSuTJSYODhLSD_query, vSSiLTEBNopsSd_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value });
                }
            };
        try(features.FEh7wf7gcXHisKq_2(id));
        features.FlUZjTMHrlTw7CN_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var FFBHZvRbrlcsnY_query;
                    FFBHZvRbrlcsnY_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$5zbbrO2f7DqctopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var VRYPcCiSzcfxey_query;
                    VRYPcCiSzcfxey_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$5zbbrO2f7DqctopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var OnekFtuaDtmbox_query;
                    OnekFtuaDtmbox_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$5zbbrO2f7DqcbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var IoeUJyWaZteFaB_query;
                    IoeUJyWaZteFaB_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$5zbbrO2f7DqcbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "FlUZjTMHrlTw7CN_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([FFBHZvRbrlcsnY_query, VRYPcCiSzcfxey_query, OnekFtuaDtmbox_query, IoeUJyWaZteFaB_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(3.1 * millimeter), 'expression' : "3.1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(3.1 * millimeter), 'expression' : "3.1 mm" }.value });
                }
            };
        try(features.FlUZjTMHrlTw7CN_1(id));
        features.FpNBgN7sJq44D3n_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var irtDGJnEUyGIdq_query;
                    irtDGJnEUyGIdq_query=qCompressed(1.0,"&2e1$eJx9UtGSmjAU/ZnbRx0TBZZHhLAyKmrC1HVfmABBaJVgjFT36xt02mm3Y9+SnHvPOffcfJlasLkIdVtaLINCqLoTRajk0cP+aGkzhKGoz/yY1fsL17VsAq65h5b4XyS5tYKhMaxo9BrF3iINyJrEAYn9HXNBqnpfN/xw9mxDbDEOotG1vvVdUw7k94VNgASvxLip6rOW6vH4Aj4lXhKtYgPIVqi7ZFRMMUSFhxhCQxvCkT62b/nb9UTtfHRL0Y9aiVVr1E/9iHeiAticJP4sJXESJTsm4Pxd6Lx6GIgKlhsi6yPL1AqXTnDKM6m1PPaeqUVt6tAX6tKM5rSggg3QeDgGLdv/4BM4iFI/KciHA2TD6fQ+n/k32W3F+1MmbkpNDM9hC0zGlaaW75gQQ88nfRFzoD4zzZUOqevnj6xcCINqvKwWh+lk25W7LEWyJVetLoWgeZ+2t057hrsc6hdOMR3TiYf+NvCLcCAg/Cjtr1a5dTdqi8NViv4YcQJ47zqxiza4ua5NOxKf+jE267uKRdd988s5n3eznsB8E7Yl6+Tu5ZPqALtDx0ySSXkQvJHt9HEwXS5EcUIoI37yE+dI5a0=",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "FpNBgN7sJq44D3n_1", { "entities" : qUnion([irtDGJnEUyGIdq_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.7 * millimeter), 'expression' : "0.7 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FpNBgN7sJq44D3n_1(id));
        features.FhXxT5vJBBsiJ7w_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var DQXtzFpqwhljaT_query;
                    DQXtzFpqwhljaT_query=qCompressed(1.0,"&29c$eJx9UV2P2jAQ/DPbRxA2+XwMjgMRRwA7KrqnyEkcSA9wzjEc9NfXgarqtdK92Tu7szOz32YubC9S31cuL6GWur3KOtHqFGEysTWEoW57cSrb/UWYVp1jYUSEVvh/JL93kqMprFk6T7PopYjphmYxzcgrD0Hpdt+exbGP0INYgDyb1tyHqZkA+ufDHaDxnFo1h7Y3Sj+LARBGozxdZxZQndSPlWk9w5DWEeIIjT1IymBK+lSWh23ox0Ex+Wi1XHd2+/tg8UFUA1/SnCwKmuVp/sol9G/SVIengLTmlSU63QOcvVHWJO+6VMaoE3OJb5UlEaHMZwELSfXcGoJNa/4RLlY8oobxpJiojt6MvtSSVdYm39FNXgyD1rfH0BAew2zKnMgZkmAu8z5TjiQkPxvvu9vswq3e4WRdIFaxmkkrboQcwPvQz0K0xefb5jMFQ+J35wjV4ykY1X3V4MBRNuarDhfs3Q7GwsgZcO5D23MjtEn+EowCSCY3+XK9/iDNUiyvi0HxcLRo87D+j8kR9sa+ja5U6ijFWXWz58POhJBmOWWckvwXqWHQkw==",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "FhXxT5vJBBsiJ7w_2", { "entities" : qUnion([DQXtzFpqwhljaT_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.625 * millimeter), 'expression' : "1.625 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FhXxT5vJBBsiJ7w_2(id));
        features.FUWCoazQXhIczXj_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFUWCoazQXhIczXj_1 = { "B6eCCHsfv4WA" : [-0.006250409768784209, 1.0326411962271174E-18, -1.0, 1.6521175961683873E-16, -0.006250409768784209, 0.006250409768784209] };
                    {
                    }
                    var ZjiuGndIOJCQyo_query;
                    ZjiuGndIOJCQyo_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FUWCoazQXhIczXj_1", { "sketchPlane" : qUnion([ZjiuGndIOJCQyo_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "B6eCCHsfv4WA", { "construction" : false, "index" : "0" });
                    {
                        var rhxOgROYmwGuvN_query;
                        rhxOgROYmwGuvN_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "B6eCCHsfv4WA.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "B6eCCHsfv4WA.start", "externalSecond" : qUnion([rhxOgROYmwGuvN_query]) });
                    }
                    {
                        var HyCKFgibYdpVGd_query;
                        HyCKFgibYdpVGd_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "B6eCCHsfv4WA.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "B6eCCHsfv4WA", "externalSecond" : qUnion([HyCKFgibYdpVGd_query]) });
                    }
                    skSetInitialGuess(sketch, initialGuessFUWCoazQXhIczXj_1);
                    skSolve(sketch);
                }
            };
        try(features.FUWCoazQXhIczXj_1(id));
        features.FubP8nK6CVHAmxK_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFubP8nK6CVHAmxK_1 = { "v6ixvoICD38j.bottom" : [-0.0019105165810003335, -0.003, -1.0, -1.2246467991473532E-16, -0.007910516581000334, 0.0040894834189996645], "v6ixvoICD38j.top" : [-6.123233995736815E-20, 0.003000000000000001, -1.0, -1.2246467991473532E-16, -0.005999999999999998, 0.006], "v6ixvoICD38j.left" : [0.005999999999999999, -4.999999999999993E-4, -1.8369701987210297E-16, 1.0, -0.0025, 0.003500000000000001], "v6ixvoICD38j.right" : [-0.005999999999999999, -5.000000000000017E-4, -1.8369701987210297E-16, 1.0, -0.0024999999999999988, 0.003500000000000002], "v6ixvoICD38j.middle" : [0.0, 0.0] };
                    {
                    }
                    var MWTgLMQHIURhPO_query;
                    MWTgLMQHIURhPO_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "FubP8nK6CVHAmxK_1", { "sketchPlane" : qUnion([MWTgLMQHIURhPO_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "v6ixvoICD38j.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "v6ixvoICD38j.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "v6ixvoICD38j.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "v6ixvoICD38j.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "v6ixvoICD38j.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "v6ixvoICD38j.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "v6ixvoICD38j.middle", "localEntity1" : "v6ixvoICD38j.top.start", "localEntity2" : "v6ixvoICD38j.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "v6ixvoICD38j.middle", "localEntity1" : "v6ixvoICD38j.top.end", "localEntity2" : "v6ixvoICD38j.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.top", "localSecond" : "v6ixvoICD38j.left" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.bottom", "localSecond" : "v6ixvoICD38j.top" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.left", "localSecond" : "v6ixvoICD38j.right" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.top" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.bottom.start", "localSecond" : "v6ixvoICD38j.left.start" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.bottom.end", "localSecond" : "v6ixvoICD38j.right.start" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.top.start", "localSecond" : "v6ixvoICD38j.left.end" });
                    }
                    {
                        skConstraint(sketch, "v6ixvoICD38j.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.top.end", "localSecond" : "v6ixvoICD38j.right.end" });
                    }
                    {
                        var lwLGRNKQVpuGUm_query;
                        lwLGRNKQVpuGUm_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "v6ixvoICD38j.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.middle", "externalSecond" : qUnion([lwLGRNKQVpuGUm_query]) });
                    }
                    {
                        skConstraint(sketch, "dLcS8QOFeWf3", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 1.0006889714606921, "labelDistance" : -0.014895795213254692 * meter });
                    }
                    {
                        skConstraint(sketch, "JMeOQNwWnuov", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "v6ixvoICD38j.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(12 * millimeter), 'expression' : "12 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.46170697227712093, "labelDistance" : -0.006628443730886012 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFubP8nK6CVHAmxK_1);
                    skSolve(sketch);
                }
            };
        try(features.FubP8nK6CVHAmxK_1(id));
        features.FUh4ISatx9jGLhg_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var IWMOleItQCBMVh_query;
                    IWMOleItQCBMVh_query = qSketchRegion(id + "FubP8nK6CVHAmxK_1", true);
                    var XCVGxmtEPZdUAt_query;
                    XCVGxmtEPZdUAt_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 6" }
                    extrude(context, id + "FUh4ISatx9jGLhg_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([IWMOleItQCBMVh_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(18 * millimeter), 'expression' : "18 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([XCVGxmtEPZdUAt_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FUh4ISatx9jGLhg_1(id));
        features.FSlJx9skRat01sB_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var HvwxmnJCGhBvvy_query;
                    HvwxmnJCGhBvvy_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FubP8nK6CVHAmxK_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$v6ixvoICD38jbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FUh4ISatx9jGLhg_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var hibWPTCveypKEs_query;
                    hibWPTCveypKEs_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FubP8nK6CVHAmxK_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$v6ixvoICD38jtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FUh4ISatx9jGLhg_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var FAhhrwnkMuyBVR_query;
                    FAhhrwnkMuyBVR_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FubP8nK6CVHAmxK_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$v6ixvoICD38jbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FUh4ISatx9jGLhg_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var xXLSPsOcNrOggF_query;
                    xXLSPsOcNrOggF_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FubP8nK6CVHAmxK_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$v6ixvoICD38jtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FUh4ISatx9jGLhg_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 5" }
                    fillet(context, id + "FSlJx9skRat01sB_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([HvwxmnJCGhBvvy_query, hibWPTCveypKEs_query, FAhhrwnkMuyBVR_query, xXLSPsOcNrOggF_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value });
                }
            };
        try(features.FSlJx9skRat01sB_1(id));
        features.F5aH4aXlF3ufnPT_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xDDrJjsyxeZXbj_query;
                    xDDrJjsyxeZXbj_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXY50GAfEYQ9CMijahnfHEBEklVgmFYPHvCzrjpTMe39t9+3b3ZebBe6vq69oXyIFcN/Kc6UMrrTZlKK3EaO38R5JrpQQaw4azOYvxKg3plsYhjclOTMHU+qBLeWqwS97WnpCgSqvtdbiaSaCPQbhAwzkVGRS6saa+LwMgnOKEbeIeMJWqby9ZPnOA5RgJhEY+RG22DcqlTz4X+NwtU/Sra7Wp+u8/Q5ybUA5iSROySGmcsGQnFDTfyu6LuwGWi30vdPF1dzGMhOPgmBlrzXnwzF3ucZ9PeMAlz/ie5+IVOaMxWFM9wV04qS/7hOBB301huUv8PnyECR1IYgK6EVbWNuIBye4ZpxB9FC4T0nbT43xVHFJkKtrZus0Vz4aW8DYdFP4A99GRqg==",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "F5aH4aXlF3ufnPT_1", { "entities" : qUnion([xDDrJjsyxeZXbj_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F5aH4aXlF3ufnPT_1(id));
        features.FfdzeTzBc0I0iaF_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var nOHjvvOHpHrXAj_query;
                    nOHjvvOHpHrXAj_query=qCompressed(1.0,"&299$eJx9UUtz2jAQ/jPbIwzy20cjy6AhGCK57eTkkW2BlQBybEHg31eGtjNNZ3LTavd77X6b+/B8lv1t7fMKGtmri2yyXh8TB8/WAUcONGoQx0rtz8IofUqFEQlaO/93ilsnOXJhw+iC5slTmZItyVOS4xceg+7VXp3EYUg8S+xzAfJklLmNqLkA8rfgHpB0QaybVg1G94/PCDAjSUE3uW3oTvZ3SdrMHaBNgjhC0wCyKnLxQGXVPsdhGpWzD9XLTWfV38eId6IG+IoUeFmSvKDFC5cwvElTtw8DtOG1JTreIid/I2yXvfeVNkYfR8/MZwELWcRiVrGaNUzyCXKnLhjdfdH34CB35osBH+xuWsN8HNrwWYLJOMRDUAM3ojcZi3H9yBiDvc3iI16ueUIM41k50x25mv7cSFaPW0q25chwl0PjoZjDXOYl6F8DfwgnErJztY1OqwD/WCbH66pEv63V0wny4BKo60VTnLrRq4Uj8QmPdpB9bz3KhbnGr4undj8S2PPyn2Rb3L18Up04wTS0SSqtD1KcdDd/PCwqBpoXhHGCi18L7tBi",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FfdzeTzBc0I0iaF_2", { "entities" : qUnion([nOHjvvOHpHrXAj_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FfdzeTzBc0I0iaF_2(id));
        features.FWEmTtXXyRKXYgw_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wuqHNLzlLtjYXC_query;
                    wuqHNLzlLtjYXC_query=qCompressed(1.0,"&246$eJx9UdlygkAQ/JnJo5aLHPLIsShRQXepmOSFWmBRKsq5JuLXZ41VqRyljzM9090z/WBrsD7ytl9qFCmQFR07JMX2yERRlS4TzEJL5T8S9TWnaAwh8ad+YC1iF69w4OLAeaEmVG2xLUq27yzDGUliBrwUhegvWzYD/F1QFbA7xTSBXdGJqr02J+AQbEV+GEigqnn7JelntgJ+ZiGK0FAHbyQO9XP6fGqIno76GH0ULQ9rqd5czvkiyoDOceTMYhxEfvRCOXRvXKS7qwE/o6kk0s5J0oZKbrhNmlRCVIeLZ6ISjejEIBPCSEJSktEBUoZjEFV9B1dhz3NxYyAdDpAGTfM6nzl99b7hrzeZTDlqwB1YA/nj3R8lJ7l+Z5CBd871Jy3fmOt2o3hhjH54GIOyNY3ARGulPK2I6ugyB89y8G8WE7w6sLeB0T02quqOyxjJ23fskPOWJDJUeyEjjy+LnyLUtf0=",id);
                    var ictxhExvNMENsp_query;
                    ictxhExvNMENsp_query=qCompressed(1.0,"&201$eJx9UV1vgkAQ/DPbR42HfD7ycVisotyRWp8IyCEXBRTOWvrre2jaxDTxcXdnZ2ZnXxwNogtr+6VGkQI579Iq4/tLKnhTe6lIbbRU/k/i/sQomsKKBLMgtBeJh9c49HDobqkFTcv3vE6Pna25E0mcAqsFF/2w5aSA/wqqAvZmmGZQ8k407b1pgkuwHQerUA6aE2tvkkHuKBDkNqIIjXXwM3PqdgHLysgyPDOZXHnLViepfh7OuRHlQN9w7L4mOIyDeEsZdAcmduXdQJDTnSSqelMJD5gU/rnNGiGaavBMVKIRnRjEdLO75CgH/7vQ37ViY0XtRvFXCSIZ2ZGBZiSzUPaWEVooUuqv9SMFQb/IETLGUxDN6RlAhSMrxDOEBjLhUhDV1WWEvu3iR68W+OXHV6x9zh2n43PjmihSskyrgrUkk/9wFvJbybD4AwqAoOM=",id);
                    var yxMAuhYShmcEty_query;
                    yxMAuhYShmcEty_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FubP8nK6CVHAmxK_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$v6ixvoICD38jbottomR4C6S4$FACER6R7R8CbA1S11.9$F5aH4aXlF3ufnPT_1opChamferRbSa$BLEND_FACE",id);
                    var gTXfxrrNhlkVjY_query;
                    gTXfxrrNhlkVjY_query=qCompressed(1.0,"&1fe$eJx9UdGOgjAQ/Jm9R42gID5CKdqoqC25xCfSQpWeIgrVU7/+il4uubvEx93ZmZ2dfQscWJ1lfZs7zLIhVw0vhdqeuVbVIeSa+9bc/o8kt6NkVh8WlIxJ7M/SEC9xHOIYrdkIqlpt1YHvG99BPSPMQR600reWFXDAPwUbAA7HmAkoVKOr+tn0AFHsJ2QRG6A6yvqxkuSBDST3LWZZXRci4fVRQ6QoVqNh6KW9T1XLxdFsP7XnPIRyYFOcoEmK44Qkayah2UmdFU8DJGeZESpvnh3vMN1Ep1pUWldl65kOqENdOqQe5VTQjOasY9ndPujq+AIfwF5u9IsBB0w2xZ8JJJ5XdXKIzmLpHaYuep/45XWaWt/crNsxcV9cdb1UBIV974MOkGvyi3yEf6uMINrkd5ncg6xHeopHqW08F7zcyJoK84xgZl6VtsQvBgmhkg==",id);
                    annotation { "Feature Name" : "Fillet 7" }
                    fillet(context, id + "FWEmTtXXyRKXYgw_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([wuqHNLzlLtjYXC_query, ictxhExvNMENsp_query, yxMAuhYShmcEty_query, gTXfxrrNhlkVjY_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.FWEmTtXXyRKXYgw_2(id));
        features.FzhctWzoYy3dceU_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dsRKWORPDxqRDa_query;
                    dsRKWORPDxqRDa_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    var iumumHFDUTjdZs_query;
                    iumumHFDUTjdZs_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FUWCoazQXhIczXj_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$B6eCCHsfv4WA",id);
                    annotation { "Feature Name" : "Transform 1" }
                    transform(context, id + "FzhctWzoYy3dceU_1", { "entities" : qUnion([dsRKWORPDxqRDa_query]), "transformType" : TransformType.ROTATION, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([iumumHFDUTjdZs_query]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(90 * degree), 'expression' : "90 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FzhctWzoYy3dceU_1(id));
        features.FaxUbstroQ36vN9_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFaxUbstroQ36vN9_1 = { "ahcFbnbVEEw6.0" : [-0.006, -0.0029999999999999983, -1.0, 1.9274705288631188E-16, 0.0017499999999999998, -1.0, 1.9274705288631186E-16, 1.5707963267948968], "ahcFbnbVEEw6.1" : [-7.847558581799836E-19, -0.004749999999999999, 1.0, -1.6521175961683873E-16, -0.005999999999999999, 0.006000000000000001], "ahcFbnbVEEw6.2" : [0.006, -0.003, -3.8549410577262376E-16, -1.0, 0.0017499999999999998, -1.0, 3.8549410577262376E-16, 1.570796326794897], "ahcFbnbVEEw6.3" : [0.00775, -4.95635278850516E-19, -7.395570986446986E-32, 1.0, -0.0029999999999999996, 0.0030000000000000005], "ahcFbnbVEEw6.4" : [0.006, 0.003, 1.0, -1.9274705288631188E-16, 0.0017499999999999998, -1.0, 1.9274705288631186E-16, 1.5707963267948968], "ahcFbnbVEEw6.5" : [-9.499676177968232E-19, 0.004750000000000001, -1.0, 1.6521175961683873E-16, -0.006000000000000001, 0.005999999999999999], "ahcFbnbVEEw6.6" : [-0.006, 0.003000000000000002, 0.0, 1.0, 0.0017499999999999998, -1.0, 0.0, 1.5707963267948966], "ahcFbnbVEEw6.7" : [-0.00775, 3.0977204928157267E-18, 2.465190328815662E-32, -1.0, -0.0029999999999999988, 0.0030000000000000014], "sRqQo8CfIBry" : [-0.004, 0.0, 1.0, 0.0, 0.0025, -1.0], "8GgbzeMhxhlh" : [0.004, 1.4695761589768239E-18, 1.0, 0.0, 0.0025, -1.0], "oEAItqOkRj0W" : [-3.1062170973601136E-4, 0.0, 1.0, 0.0, -0.0036893782902639887, 0.004310621709736012], "ahcFbnbVEEw6.6.offset" : [0.0, 0.0, 0.0, 0.0], "ahcFbnbVEEw6.1.offset" : [0.0, 0.0, 0.0, 0.0], "ahcFbnbVEEw6.0.offset" : [0.0, 0.0, 0.0, 0.0], "ahcFbnbVEEw6.2.offset" : [0.0, 0.0, 0.0, 0.0], "ahcFbnbVEEw6.3.offset" : [0.0, 0.0, 0.0, 0.0], "ahcFbnbVEEw6.4.offset" : [0.0, 0.0, 0.0, 0.0], "ahcFbnbVEEw6.5.offset" : [0.0, 0.0, 0.0, 0.0] };
                    {
                    }
                    var DIjRPJtmkxlpty_query;
                    DIjRPJtmkxlpty_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "FaxUbstroQ36vN9_1", { "sketchPlane" : qUnion([DIjRPJtmkxlpty_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skArc(sketch, "ahcFbnbVEEw6.0", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ahcFbnbVEEw6.1", { "construction" : false, "index" : "0" });
                    skArc(sketch, "ahcFbnbVEEw6.2", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ahcFbnbVEEw6.3", { "construction" : false, "index" : "0" });
                    skArc(sketch, "ahcFbnbVEEw6.4", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ahcFbnbVEEw6.5", { "construction" : false, "index" : "0" });
                    skArc(sketch, "ahcFbnbVEEw6.6", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "ahcFbnbVEEw6.7", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "sRqQo8CfIBry", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "8GgbzeMhxhlh", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "oEAItqOkRj0W", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.7.start", "localSecond" : "ahcFbnbVEEw6.6.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.6.start", "localSecond" : "ahcFbnbVEEw6.5.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.4.start", "localSecond" : "ahcFbnbVEEw6.3.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.1.start", "localSecond" : "ahcFbnbVEEw6.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi4", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.5.start", "localSecond" : "ahcFbnbVEEw6.4.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi5", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.7.end", "localSecond" : "ahcFbnbVEEw6.0.start", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi6", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.2.start", "localSecond" : "ahcFbnbVEEw6.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "ahcFbnbVEEw6.coi7", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "ahcFbnbVEEw6.3.start", "localSecond" : "ahcFbnbVEEw6.2.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var heEtGPtsnMsKzv_query;
                        heEtGPtsnMsKzv_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var dKJRHxkZQARVhU_query;
                        dKJRHxkZQARVhU_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.distance", { "constraintType" : ConstraintType.DISTANCE, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(heEtGPtsnMsKzv_query, dKJRHxkZQARVhU_query)]), "localSecond" : "ahcFbnbVEEw6.7", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5, "labelDistance" : 5.000000000000005E-5 * meter, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var GDqMOAhPaDPTmz_query;
                        GDqMOAhPaDPTmz_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var vakwunuRaADsuY_query;
                        vakwunuRaADsuY_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var fxqkjhdoRTlKev_query;
                        fxqkjhdoRTlKev_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var sPeaxdHIbTaTam_query;
                        sPeaxdHIbTaTam_query=qCompressed(1.0,"&3cc$eJx9U1t3ojAQ/jOzj3pMlIuPCEE5Ldgm7LH1hUMgVrZoMEZb++s3oN1u123fSL7JzHcZfkwsuD8IdYptxoHXYluKMlRy4yF/EFsMYSirfb7h1dMh15XcBrnOPRTjayQ9NYKhIcxpNI0S7zYLyB1JApL4j2wMUlVP1Tav9x7uGucgtrrSp/bVJAfy58BGQIIpMWzW1V5Ldb50wafES6N5YgDZCNWNjMoJhqj0EEOob0M40JvmoXh43VG7GJwy9FIpMW/M9F0rsWtUArshqT/LSJJG6SMTsH8WulifCUQlK/pDsN44V3O8coJdoWXTEqYWtalDXTqmnBa0pIL10LA/glqs9AfoF2cyYwiD9TBe39aT0eK4euQZkg151epQCloY9WxB7tLsovTie7TV8uI7h1Ko6njJorXMpqj1nWI6pCNv9JnT+9iegJC7Q38fCb6+HzuBmw0ubAtj0Obk4uSZ0FW4U1xqLTf/SEPiXRse9HtoBN/j9re4BSbztTHHd0yooeeTtoo5UO2ZzpVO/+KNjGFKTl/Gs5h5RFMWtsTb2L27rH165YD9TSo9jICiAUX4i6KiE7fbLW9m/kkeF2L5VTdc/k/nJxhbYCCcdxjmaeuDYwqw+Lg+K+0ht++Y3eBS1iLfymZy/jBKLYgJnZLrSF0I65/LX2k8U3X64vhJu0lhVddCd4s0uTU/WbdIvwFjVyka",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.6.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.6", "externalMaster" : qUnion([qCoEdge(GDqMOAhPaDPTmz_query, vakwunuRaADsuY_query)]), "externalSecond" : qUnion([qCoEdge(fxqkjhdoRTlKev_query, sPeaxdHIbTaTam_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var ixbRrBPRYlgYbO_query;
                        ixbRrBPRYlgYbO_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var hmepHLzqyQIHXu_query;
                        hmepHLzqyQIHXu_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var dfOuvQwitHdrWb_query;
                        dfOuvQwitHdrWb_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var CAJMCiZsfEYYQE_query;
                        CAJMCiZsfEYYQE_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$5zbbrO2f7DqcbottomR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.1.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.1", "externalMaster" : qUnion([qCoEdge(ixbRrBPRYlgYbO_query, hmepHLzqyQIHXu_query)]), "externalSecond" : qUnion([qCoEdge(dfOuvQwitHdrWb_query, CAJMCiZsfEYYQE_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var pPUewyhlQBVyGk_query;
                        pPUewyhlQBVyGk_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var mglHGsOupgOnDA_query;
                        mglHGsOupgOnDA_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var mzuINpwfVtyMTW_query;
                        mzuINpwfVtyMTW_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var FuVNgOCehaDomg_query;
                        FuVNgOCehaDomg_query=qCompressed(1.0,"&3cc$eJx9U1t3ojAQ/jOzj3pMFMFHhKCcCtqEPVZfOARiZYsGY3qxv34D2u123fpG8k1mvsvwY2zB/bNQp2jIOPBK7AtRBEruXOT1IoshDEV5zHa8fHzOdCn3fqYzF0X4GklOtWCoD3MaTsLYnaU+WZDYJ7G3YiOQqnws91l1dHHbOAOx16U+Na/GGZA/BzYA4k+IYbMtj1qq86UDHiVuEs5jA8haqHZkWIwxhIWLGELdIQQ9vasf8oe3Ax3mvVOKXksl5rWZfmgkto0KYHck8aYpiZMwWTEBxyeh8+2ZQFiw3DSy3jlXc7yx/UPOpdZy13CmFh1Smzp0RDnNaUEF66B+dwCV2OhP0MvPfEYQ+Nt+tJ1V48HyZbPiKZI1edPquRA0NwawJVkk6UXsxfpwr+XFeg6FUOXLJY7GtSFFjfUU0z4duIOvnD7GdgQE3Ol7x1Dw7f3I9p20d2GbdztoALuTg+MnQjfBQf0jC4kPXbjX7YOW9a2CDhrCLdwCk/nWOOPZJtTA9UhTxWwoj0xnSid/kUbGLSUnr6NpxFyiKQsa1k3s7iJtnl7JN6fejVQ6GANF+JuKvMUPh/Xd1DvJl6VYf9cKF//T+QXGFhgIZy2GedL4YJsCLD6vz0o7yOnaZjG4lJXI9rIenz+MUgsiQifkOk8Hgurn+lcSTVWVvNpe3KxRUFaV0O0WjWfmJ2u36DeUHyka",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.0.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.0", "externalMaster" : qUnion([qCoEdge(pPUewyhlQBVyGk_query, mglHGsOupgOnDA_query)]), "externalSecond" : qUnion([qCoEdge(mzuINpwfVtyMTW_query, FuVNgOCehaDomg_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var ENvojoETTbWWFt_query;
                        ENvojoETTbWWFt_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var jbOLydSPKAOXLF_query;
                        jbOLydSPKAOXLF_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var rTRVmIWnxMmLTf_query;
                        rTRVmIWnxMmLTf_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var agQlTYrjeEqpTH_query;
                        agQlTYrjeEqpTH_query=qCompressed(1.0,"&3e8$eJx9U11zojAU/TN3H3VMBMFHhKBMC9qEHdu+MARiZYsGY9TaX78B7XZ3O/Utybkf55x782Niw8NBqHM8Yhx4LbalKEMlNx7yB7HNEIay2ucbXr0ccl3JbZDr3EMx/oqk50YwNIQ5jaZR4t1nAVmQJCCJ/8TGIFX1Um3zeu/hrnAOYqsrfW6zJjmQPxdmAQmmxLBZV3st1eXRBZ8SL43miQFkI1TXMionGKLSQwyh/gjCgd40j8Xj246OisE5Q6dKiXljuu9aiV2hEtgdSf1ZRpI0Sp+YgP2r0MX6QiAqWWEK2e+cqzleOcGu4FJruWk5U5uOqENdOqacFrSkgvXQsG+DkbbWn6hfXAiNIQzWw3h9X0+s5XH1xDMkG/Km1aEUtDAOsCVZpNlV7dX7aKvl1XsOpVDV8TqP1rYRRa33FNMhtTzrX1IfbXsCQu4O/X0k+Pph7ARuNrjSLfo9ZMHm7OLkldBVuFP/6ULiQxge9IegZXMrwIJarPStiB4aAbV9xww19HzShjAHqj3TudLpX5yRMUvJ6Wk8i5lHNGVhS7odu7fI2tQv6s1tcGMqPYzhJmx9Bxdd7m73fDfzz/K4FM/f1cHiVp0O7vRTnHcY5mlrkGMCsPh8vrjQQ27fMTvDpaxFvpXN5HIwLtgQEzolX0ftQlj/fP6VxjNVpyfHT9oNC6u6FrpbsMm9+YDdgv0GH6Uwpw==",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.2.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.2", "externalMaster" : qUnion([qCoEdge(ENvojoETTbWWFt_query, jbOLydSPKAOXLF_query)]), "externalSecond" : qUnion([qCoEdge(rTRVmIWnxMmLTf_query, agQlTYrjeEqpTH_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var MebIOtcgusbeKz_query;
                        MebIOtcgusbeKz_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var tPZZgGzWOUjKeK_query;
                        tPZZgGzWOUjKeK_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var coHPUWEiBKktmI_query;
                        coHPUWEiBKktmI_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var eaQVCTOofZNgmB_query;
                        eaQVCTOofZNgmB_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$5zbbrO2f7DqcrightR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.3.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.3", "externalMaster" : qUnion([qCoEdge(MebIOtcgusbeKz_query, tPZZgGzWOUjKeK_query)]), "externalSecond" : qUnion([qCoEdge(coHPUWEiBKktmI_query, eaQVCTOofZNgmB_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var weShJijEeLHmcM_query;
                        weShJijEeLHmcM_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var nzkTguYjxuIJIW_query;
                        nzkTguYjxuIJIW_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var UVJfVMcmblYbtr_query;
                        UVJfVMcmblYbtr_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var HaNiDBFFzOMiko_query;
                        HaNiDBFFzOMiko_query=qCompressed(1.0,"&3e8$eJx9U1tzojAU/jNnH3VMlIuPCEGZCtqEHasvDIFY2aLBGLX21y+gbXfXWd9IvpNzvsvhx8iA56NQl9BkHHgpdrnIfSW3DnJ7ocEQhrw4pFtevB5TXcidl+rUQSG+R+JLJRjqw4wG4yBypolH5iTySOQu2RCkKl6LXVoeHNw2TkHsdKEvzatRCuTrwAZAvDGp2WyKg5bqemmDS4kTB7OoBmQlVDsyyEcYgtxBDKGuCX5Pb6uX7OV9T82sd0nQuVBiVtXT943EtlEO7InE7iQhURzESybg8CZ0trkSCHKWdftgfHCuZnhteftMy6ohTA1qUovadEg5zWhOBeugfteAWtdGf6NudmUzBN/b9MPNtBwNFqf1kidIVuRdq2MuaFbLZwsyj5Ob1JvxwU7Lm/EccqGK0y2MxjOTosZ4immfDpzB36Q+x3YE+Nzuu4dA8M3z0PLspHejm9UObS82jt4IXft7xaXWcvuPNiQ+xeFet4MG8AgfQCnW+nEHE6jhWnWovuOSpoRZUByYTpWO/6CNar+UHJ+Hk5A5RFPmN7yb2J150jy9M8B8kEoHI6Co97DiThr/8qnRvd+vnibuRZ4WYvW/Plg86tPCrX6K0xbDPG4MsuoCLL6vry50kN216rXhUpYi3clqdP2oXTAgJHRM7tO2wS9/rn7F4USV8dlyo2bJ/KIshW53bDStf8B2x34D7skwpw==",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.4.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.4", "externalMaster" : qUnion([qCoEdge(weShJijEeLHmcM_query, nzkTguYjxuIJIW_query)]), "externalSecond" : qUnion([qCoEdge(UVJfVMcmblYbtr_query, HaNiDBFFzOMiko_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var ZXclZqOsFjjRkv_query;
                        ZXclZqOsFjjRkv_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var IrgDVlMgmMrmlS_query;
                        IrgDVlMgmMrmlS_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$5zbbrO2f7DqcleftR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        var lLIGEEnayjJNnI_query;
                        lLIGEEnayjJNnI_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                        var wHJqrEUJUHOCuL_query;
                        wHJqrEUJUHOCuL_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$5zbbrO2f7DqctopR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "ahcFbnbVEEw6.5.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "0", "name" : "", "localOffset" : "ahcFbnbVEEw6.7", "localSecondOffset" : "ahcFbnbVEEw6.5", "externalMaster" : qUnion([qCoEdge(ZXclZqOsFjjRkv_query, IrgDVlMgmMrmlS_query)]), "externalSecond" : qUnion([qCoEdge(lLIGEEnayjJNnI_query, wHJqrEUJUHOCuL_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var mgwkbdJdzStzVD_query;
                        mgwkbdJdzStzVD_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "sRqQo8CfIBry.centerSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "sRqQo8CfIBry.center", "externalSecond" : qUnion([mgwkbdJdzStzVD_query]) });
                    }
                    {
                        var EmwebYrBqPDhvC_query;
                        EmwebYrBqPDhvC_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "8GgbzeMhxhlh.centerSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "8GgbzeMhxhlh.center", "externalSecond" : qUnion([EmwebYrBqPDhvC_query]) });
                    }
                    {
                        skConstraint(sketch, "myDHHpVtFxYD", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "8GgbzeMhxhlh", "localSecond" : "sRqQo8CfIBry" });
                    }
                    {
                        skConstraint(sketch, "oEAItqOkRj0W.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oEAItqOkRj0W.start", "localSecond" : "sRqQo8CfIBry.center" });
                    }
                    {
                        skConstraint(sketch, "oEAItqOkRj0W.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "oEAItqOkRj0W.end", "localSecond" : "8GgbzeMhxhlh.center" });
                    }
                    {
                        var PVCVMhGOZtHEDA_query;
                        PVCVMhGOZtHEDA_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "TtQMCbruvZZT", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "externalEntity1" : qUnion([PVCVMhGOZtHEDA_query]), "localEntity2" : "oEAItqOkRj0W" });
                    }
                    {
                        skConstraint(sketch, "BGyRkCVAFAjN", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "oEAItqOkRj0W", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.46243728913528054, "labelDistance" : 0.0014279015991940092 * meter });
                    }
                    {
                        skConstraint(sketch, "FYTRGN5VKqJ6", { "constraintType" : ConstraintType.DIAMETER, "index" : "0", "name" : "", "localFirst" : "8GgbzeMhxhlh", "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "labelRatio" : 1.9580046232820991, "labelAngle" : -0.685086399806199 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFaxUbstroQ36vN9_1);
                    skSolve(sketch);
                }
            };
        try(features.FaxUbstroQ36vN9_1(id));
        features.FavwKHuMEvusZlV_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var JAAOSASzwDQRHY_query;
                    JAAOSASzwDQRHY_query = qSketchRegion(id + "FaxUbstroQ36vN9_1", true);
                    var daAViFuQMCvrad_query;
                    daAViFuQMCvrad_query=qCompressed(1.0,"&1bb$eJx9UEuPgjAQ/jOzxzWCoHDkUbTZFXRKsvFEWqnS+CiWGpd/v7gke9nE48w3873eYh+2d2n6tc8cF2rV8YtQxzu3Sl9TbnnkrN3/SNm3kjkzKJAuaR59VinZkDwlebJjIWijjurKz13kJdOBmIO8WmX751fMgfwNzAOSLgkT0KjOajMuA0iQRCUt8gHQrTS/krSOXaB15DDHmcwhE8Es6agUzTZcpEE1fSgji3ZQvz3j/BLVwD5Imawqkpe03DEJ3UnafTMaoDXbD0SXPnDzE8FDdjNCW6svT8/ooY9zXGCAHAXusWbvjjuZgdXtC9yDszzYFwc+DN00Fr1kPoSPi3Q3HiViDBZCZvTyEa7WLCIWWVZNdUu+rbnXEsXQJPsim7J6Pv4AfTaOZQ==",id);
                    annotation { "Feature Name" : "Extrude 7" }
                    extrude(context, id + "FavwKHuMEvusZlV_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([JAAOSASzwDQRHY_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([daAViFuQMCvrad_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FavwKHuMEvusZlV_1(id));
        features.F10xV5UBTijhOWQ_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessF10xV5UBTijhOWQ_2 = { "wV5X5dIFZtBo.bottom" : [-0.004782295716592978, 0.005250000000000002, 1.0, 0.0, -6.346153708870136E-4, -2.3461537088701433E-4], "wV5X5dIFZtBo.top" : [-0.004782295716592978, -0.005249999999999999, 1.0, 0.0, -6.346153708870136E-4, -2.3461537088701433E-4], "wV5X5dIFZtBo.left" : [-0.005416911087479992, 1.734723475976807E-18, 0.0, -1.0, -0.00525, 0.00525], "wV5X5dIFZtBo.right" : [-0.005016911087479993, 1.734723475976807E-18, 6.123233995736766E-17, -1.0, -0.00525, 0.00525] };
                    {
                    }
                    var yIsFvtWGYtDiBQ_query;
                    yIsFvtWGYtDiBQ_query=qCompressed(1.0,"&200$eJx9kEFzgjAQhf9MeqxjUBGPEKJmLKgJdcZemARSydQCJkGlv76gM7109Lj7vd19+16CCdg2UreRy6ADcmX4t1CHhltVlSG33IeR858kbS0ZHIE1JQsS+29piDc4DnGM9mwGKq0OquRH47toGE0YB7K0yrb9VMAB/ivYGOBwgZkAhTK20vemBxDFfkLWcQeqWurbSZIHDiC5DxmEAxfM+fVdGKur7cg9x7MUXpSW67q7furfuS3KAVvhBC1THCck2TMJzJe0WXE3QHKWDSDgRTYXpdhhfHGHvV06phPq0in1KKeCZjRnr9DplPApdZ7S6QOaAUNP28pDnyTQ7UORtziIHxkV1+JY0DFyu+DmPsK9jk2BMsxybRPqIXHPZ9blc76slk2Ez435OO5SWNX4anWTSyr6hP1N2m/4BRmeo0A=",id);
                    annotation { "Feature Name" : "Sketch 9" }
                    var sketch = newSketch(context, id + "F10xV5UBTijhOWQ_2", { "sketchPlane" : qUnion([yIsFvtWGYtDiBQ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "wV5X5dIFZtBo.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "wV5X5dIFZtBo.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "wV5X5dIFZtBo.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "wV5X5dIFZtBo.right", { "construction" : false, "index" : "0" });
                    {
                        var PXLYENbMAdMEGw_query;
                        PXLYENbMAdMEGw_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$5zbbrO2f7DqctopR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "wV5X5dIFZtBo.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.bottom.start", "externalSecond" : qUnion([PXLYENbMAdMEGw_query]) });
                    }
                    {
                        var ekCsGTnjttIFub_query;
                        ekCsGTnjttIFub_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$5zbbrO2f7DqcbottomR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "wV5X5dIFZtBo.oppositeSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.top.end", "externalSecond" : qUnion([ekCsGTnjttIFub_query]) });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.top", "localSecond" : "wV5X5dIFZtBo.left" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.bottom", "localSecond" : "wV5X5dIFZtBo.top" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.left", "localSecond" : "wV5X5dIFZtBo.right" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.top" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.bottom.start", "localSecond" : "wV5X5dIFZtBo.left.start" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.bottom.end", "localSecond" : "wV5X5dIFZtBo.right.start" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.top.start", "localSecond" : "wV5X5dIFZtBo.left.end" });
                    }
                    {
                        skConstraint(sketch, "wV5X5dIFZtBo.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.top.end", "localSecond" : "wV5X5dIFZtBo.right.end" });
                    }
                    {
                        skConstraint(sketch, "5Kyj4Ii2bvSj", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "wV5X5dIFZtBo.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4031893959972256, "labelDistance" : 0.0014565790885023569 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessF10xV5UBTijhOWQ_2);
                    skSolve(sketch);
                }
            };
        try(features.F10xV5UBTijhOWQ_2(id));
        features.FtpD3BBME8AYDl4_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var jXnxwOkVvFTdwQ_query;
                    jXnxwOkVvFTdwQ_query = qSketchRegion(id + "F10xV5UBTijhOWQ_2", true);
                    annotation { "Feature Name" : "Extrude 8" }
                    extrude(context, id + "FtpD3BBME8AYDl4_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([jXnxwOkVvFTdwQ_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FtpD3BBME8AYDl4_2(id));
        features.FsUN7B5Xn0SLGkY_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var QVoftLgRPLgYpd_query;
                    QVoftLgRPLgYpd_query=qCompressed(1.0,"&1bb$eJx9UE1zgjAQ/TPbYx2DYPVIINpMK2hCtfTCBJNKWjUU4qj/vkFmeumMx923+74ecACrk2qui4AjD6RuxaHUu5Ow2hxjYUWIFt5/JLvWiqMRpIzOaRK+FjFZkiQmSZTzKZhG7/RR7NvQj4aOWIA6Wm2v3RcWQP4G7gOJ54SXUOnWmqZfTiBiJMxomjjA1Kq5SVKJPaAyRByhwRhmaHhZB284019VulkV3lk3Kq2d+k8X50Ykgb+QLHouSJLRLOcK2m9lt1VvgEq+dUTndfAeSDr7sNiUxlpz6DwznwVszJ7YhAlWsi2T/BF5gxFYU9/BfdirT3vnIADXTWWZH41deJzGeX8UlX2wKcxsHY8wXpBJmMd7v/BMTS62OUnFStck35BlVnSPv5MejgY=",id);
                    var rZcvHgpWshnnNu_query;
                    rZcvHgpWshnnNu_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Linear pattern 1" }
                    linearPattern(context, id + "FsUN7B5Xn0SLGkY_3", { "patternType" : PatternType.PART, "operationType" : NewBodyOperationType.NEW, "entities" : qUnion([QVoftLgRPLgYpd_query]), "faces" : qUnion([]), "instanceFunction" : try(featureList({})), "directionOne" : qUnion([rZcvHgpWshnnNu_query]), "distance" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "instanceCount" : { 'value' : try(roundWithinTolerance(6)), 'expression' : "6" }.value, "oppositeDirection" : false, "isCentered" : false, "hasSecondDir" : false, "directionTwo" : qUnion([]), "distanceTwo" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "instanceCountTwo" : { 'value' : try(roundWithinTolerance(1)), 'expression' : "1" }.value, "oppositeDirectionTwo" : false, "isCenteredTwo" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "fullFeaturePattern" : false, "skipInstances" : false, "skippedInstances" : [], "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FsUN7B5Xn0SLGkY_3(id));
        features.FN5Pa6AQxxJS0Kr_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var JOCIpuLjBJTNOZ_query;
                    JOCIpuLjBJTNOZ_query=qCompressed(1.0,"&1f7$eJx9kctygjAUhl8mXdYxqIhLLlEzFtCE2rEbJoFUMrUEQ1Dp0xdkpptOXZ7z/ef2nydvBnaN0G04o9ACuazZF5fHhhmpyoAZ5sLQ+kuSthIUTkBM8ApH7ksaoC2KAhT5B7oASsujLNmpdm1/3DVmQJRGmrav8hhAvwGdAhSsEOWgkLVRekg6wCfITXAcdUBVQt9H4tyzAM5dSCEc2WDJbq+8NlrtJvYlWqTwKrWIq276uT/n3igHdIMSf52iKMHJgQpQfwqTFcMCOKfZCAJWZEte8j1CV3vcr0umZEZsMicOYYSTjOT0GVqdEj6k1kM6/4dmoCbnnXL8D+zp9l+RszrybxEWt+JUkKlvd8Z5cXAYdD4fTFl0plyum3UToktTv5/2KVQVuhnd5ILw7gv0DW2TtC/8AWCioHk=",id);
                    var ZfgoOUwMMHGBlw_query;
                    ZfgoOUwMMHGBlw_query=qCompressed(1.0,"&1bb$eJx9UE1zgjAQ/TPbYx2DYPVIINpMK2hCtfTCBJNKWjUU4qj/vkFmeumMx923+74ecACrk2qui4AjD6RuxaHUu5Ow2hxjYUWIFt5/JLvWiqMRpIzOaRK+FjFZkiQmSZTzKZhG7/RR7NvQj4aOWIA6Wm2v3RcWQP4G7gOJ54SXUOnWmqZfTiBiJMxomjjA1Kq5SVKJPaAyRByhwRhmaHhZB284019VulkV3lk3Kq2d+k8X50Ykgb+QLHouSJLRLOcK2m9lt1VvgEq+dUTndfAeSDr7sNiUxlpz6DwznwVszJ7YhAlWsi2T/BF5gxFYU9/BfdirT3vnIADXTWWZH41deJzGeX8UlX2wKcxsHY8wXpBJmMd7v/BMTS62OUnFStck35BlVnSPv5MejgY=",id);
                    var QRKmyvsGcgdMnf_query;
                    QRKmyvsGcgdMnf_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCKqTuI9jnLglgibFDo9widzYUEMbB8eF9u9xGwkJIXHcnZ3ZndkLguFur+xxOeZrkMrqTyXn1uyS0RJzFIDUvdit9eteOG3aVDgRo2XwFymPneIohIJliyyPb+uUrmie0jyp+AyM1a+6Fds+js7CAlTrtDueWEQA/Sl4BDRdUH/LRvfO2KE5hYTRuMyK3AOmU/a8MpMkgEzGiCN0NYY5Gh0e8D0p9dumeLyrgy9tVdH57R8ng2chCfyGlsl1TfMyKyuuoH9XrtkMB2SSN17o6wE/YZnNnx0xa+PcEAbDbMwmbMpmbM0aJpnilyi8CsGZ7h88gq16cf8MYPDZbBzDycSbJ0VaDUNJMxibwdx1aUjIkk7jKt1GdWA6enB2LxVrfJL8ka7K+kzEDIkTmzeg296JtlG52Pm/APol2N/nE4Kf2hG/XbxXdWi6lXBO2dYLRpAUq+obpQWr7w==",id);
                    var RmimeZEEwefQbJ_query;
                    RmimeZEEwefQbJ_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCKqTuI9jnLglgibFDo9widzYUEMbB8eF9u9xGwkJIXHcnZ3ZndkLguFur+xxOeZrkMrqTyXn1uyS0RJzFIDUvdit9eteOG3aVDgRo2XwFymPneIohIJliyyPb+uUrmie0jyp+AyM1a+6Fds+js7CAlTrtDueWEQA/Sl4BDRdUH/LRvfO2KE5hYTRuMyK3AOmU/a8MpMkgEzGiCN0NYY5Gh0e8D0p9dumeLyrgy9tVdH57R8ng2chCfyGlsl1TfMyKyuuoH9XrtkMB2SSN17o6wE/YZnNnx0xa+PcEAbDbMwmbMpmbM0aJpnilyi8CsGZ7h88gq16cf8MYPDZbBzDycSbJ0VaDUNJMxibwdx1aUjIkk7jKt1GdWA6enB2LxVrfJL8ka7K+kzEDIkTmzeg296JtlG52Pm/QPBLsL/PJwQ/tSN+u3iv6tB0K+Gcsq0XjCApVtU3pTWr8A==",id);
                    var bWcDtXiMDKTzLo_query;
                    bWcDtXiMDKTzLo_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCKqTuI9jnLglgibFDo9widzYUEMbB8eF9u9xGwkJIXHcnZ3ZndkLguFur+xxOeZrkMrqTyXn1uyS0RJzFIDUvdit9eteOG3aVDgRo2XwFymPneIohIJliyyPb+uUrmie0jyp+AyM1a+6Fds+js7CAlTrtDueWEQA/Sl4BDRdUH/LRvfO2KE5hYTRuMyK3AOmU/a8MpMkgEzGiCN0NYY5Gh0e8D0p9dumeLyrgy9tVdH57R8ng2chCfyGlsl1TfMyKyuuoH9XrtkMB2SSN17o6wE/YZnNnx0xa+PcEAbDbMwmbMpmbM0aJpnilyi8CsGZ7h88gq16cf8MYPDZbBzDycSbJ0VaDUNJMxibwdx1aUjIkk7jKt1GdWA6enB2LxVrfJL8ka7K+kzEDIkTmzeg296JtlG52Pm/QPhLsL/PJwQ/tSN+u3iv6tB0K+Gcsq0XjCApVtU3pWWr8Q==",id);
                    var ZNBOYXSkvqAYOZ_query;
                    ZNBOYXSkvqAYOZ_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCKqTuI9jnLglgibFDo9widzYUEMbB8eF9u9xGwkJIXHcnZ3ZndkLguFur+xxOeZrkMrqTyXn1uyS0RJzFIDUvdit9eteOG3aVDgRo2XwFymPneIohIJliyyPb+uUrmie0jyp+AyM1a+6Fds+js7CAlTrtDueWEQA/Sl4BDRdUH/LRvfO2KE5hYTRuMyK3AOmU/a8MpMkgEzGiCN0NYY5Gh0e8D0p9dumeLyrgy9tVdH57R8ng2chCfyGlsl1TfMyKyuuoH9XrtkMB2SSN17o6wE/YZnNnx0xa+PcEAbDbMwmbMpmbM0aJpnilyi8CsGZ7h88gq16cf8MYPDZbBzDycSbJ0VaDUNJMxibwdx1aUjIkk7jKt1GdWA6enB2LxVrfJL8ka7K+kzEDIkTmzeg296JtlG52Pm/QPRLsL/PJwQ/tSN+u3iv6tB0K+Gcsq0XjCApVtU3pZWr8g==",id);
                    var qdoEhqTkRtOMrO_query;
                    qdoEhqTkRtOMrO_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCKqTuI9jnLglgibFDo9widzYUEMbB8eF9u9xGwkJIXHcnZ3ZndkLguFur+xxOeZrkMrqTyXn1uyS0RJzFIDUvdit9eteOG3aVDgRo2XwFymPneIohIJliyyPb+uUrmie0jyp+AyM1a+6Fds+js7CAlTrtDueWEQA/Sl4BDRdUH/LRvfO2KE5hYTRuMyK3AOmU/a8MpMkgEzGiCN0NYY5Gh0e8D0p9dumeLyrgy9tVdH57R8ng2chCfyGlsl1TfMyKyuuoH9XrtkMB2SSN17o6wE/YZnNnx0xa+PcEAbDbMwmbMpmbM0aJpnilyi8CsGZ7h88gq16cf8MYPDZbBzDycSbJ0VaDUNJMxibwdx1aUjIkk7jKt1GdWA6enB2LxVrfJL8ka7K+kzEDIkTmzeg296JtlG52Pm/AP4l2N/nE4Kf2hG/XbxXdWi6lXBO2dYLRpAUq+obpcWr8w==",id);
                    annotation { "Feature Name" : "Boolean 1" }
                    booleanBodies(context, id + "FN5Pa6AQxxJS0Kr_3", { "operationType" : BooleanOperationType.UNION, "tools" : qUnion([JOCIpuLjBJTNOZ_query, ZfgoOUwMMHGBlw_query, QRKmyvsGcgdMnf_query, RmimeZEEwefQbJ_query, bWcDtXiMDKTzLo_query, ZNBOYXSkvqAYOZ_query, qdoEhqTkRtOMrO_query]), "targets" : qUnion([]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FN5Pa6AQxxJS0Kr_3(id));
        features.Fw40KGQqg1pWFrz_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFw40KGQqg1pWFrz_2 = { "2Oyi1Spbp6S9" : [-0.004, 1.5308084989341912E-19, 1.0, 0.0, 0.0025000000000000005, -1.0], "2Oyi1Spbp6S9.centerSnap0" : [-0.003416911087479992, 0.0], "LfvxuPZgnfmr" : [0.004, 1.6226570088702429E-18, 1.0, 0.0, 0.0025000000000000005, -1.0], "2Oyi1Spbp6S9.perimeterSnap0" : [6.636499744601698E-16, 6.636499744601697E-16] };
                    {
                    }
                    var GtadAgCDsuHfcR_query;
                    GtadAgCDsuHfcR_query=qCompressed(1.0,"&3f9$eJyFklt3ojAUhf9M5rFdhhDUR8BgGQtqgk7tCytAKkyV0BBv8+sn6Optuuo8JnvnnO/skx8eBvOdUKcIswwUQlV7UQRKbl3H70UOgxYoqpZvs2q947qS9Yhr7sLI+qokp0YwiMCUhuMwdu/TEZmReERif8WGQKpqXdV8054LY8aBqHWlT90rjwPydmA2IKMxMTRl1WqpLpcD4FPiJuE0NoJshDq3DAvPAmHhQgbhrQMCflxkrVZyjpx9PEzhoVJi2pjuL92I50IFYBOS+HcpiZMwWTEB2meh8/ICEBYsv4WAl3mQ1dmSkIPT63Appg7t0wEd0ozmtKCC3UBknPCqal1V+9+oOWjpy1wO/KfQU6dvTYPxOvsjovJYbkqK/b4JLnB90vlYH1Qt01zphA79/JLP0OSzP0zudhHZ79rHzTKFsiFHrXaFoHmXsDtLuwrd4inslkwtiqjt2p8ZXgveCBDA3nGJF15S/S6nv+ap9UpntnFY4gdchMGj9mQmtZbbf0ax8GsclnOLgJbNNYMNNuJJX3NgYP5YqY0MxVmHTx/Gv7EgCHQzQp4XkYG7Gm3sM65lneftUYTeXpp0q7rVvM5FzLeCQOdTjO0i7nv4oe6x+/HzKkWymXGthapNjDbwp7PV15IU2QwCZJhR33RFg+8s9v8t+N3yrnwEjPGMO+78ePzJehPVAXpSbgTvADGICB2Tv565NDg=",id);
                    annotation { "Feature Name" : "Sketch 10" }
                    var sketch = newSketch(context, id + "Fw40KGQqg1pWFrz_2", { "sketchPlane" : qUnion([GtadAgCDsuHfcR_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skCircle(sketch, "2Oyi1Spbp6S9", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "2Oyi1Spbp6S9.centerSnap0", { "construction" : false, "index" : "0" });
                    skCircle(sketch, "LfvxuPZgnfmr", { "construction" : false, "index" : "0" });
                    {
                        var SHMFtfmBhuAhOg_query;
                        SHMFtfmBhuAhOg_query=qCompressed(1.0,"&3f9$eJyFklt3ojAUhf9M5rFdhhDUR8BgGQtqgk7tCytAKkyV0BBv8+sn6Optuuo8JnvnnO/skx8eBvOdUKcIswwUQlV7UQRKbl3H70UOgxYoqpZvs2q947qS9Yhr7sLI+qokp0YwiMCUhuMwdu/TEZmReERif8WGQKpqXdV8054LY8aBqHWlT90rjwPydmA2IKMxMTRl1WqpLpcD4FPiJuE0NoJshDq3DAvPAmHhQgbhrQMCflxkrVZyjpx9PEzhoVJi2pjuL92I50IFYBOS+HcpiZMwWTEB2meh8/ICEBYsv4WAl3mQ1dmSkIPT63Appg7t0wEd0ozmtKCC3UBknPCqal1V+9+oOWjpy1wO/KfQU6dvTYPxOvsjovJYbkqK/b4JLnB90vlYH1Qt01zphA79/JLP0OSzP0zudhHZ79rHzTKFsiFHrXaFoHmXsDtLuwrd4inslkwtiqjt2p8ZXgveCBDA3nGJF15S/S6nv+ap9UpntnFY4gdchMGj9mQmtZbbf0ax8GsclnOLgJbNNYMNNuJJX3NgYP5YqY0MxVmHTx/Gv7EgCHQzQp4XkYG7Gm3sM65lneftUYTeXpp0q7rVvM5FzLeCQOdTjO0i7nv4oe6x+/HzKkWymXGthapNjDbwp7PV15IU2QwCZJhR33RFg+8s9v8t+N3yrnwEjPGMO+78ePzJehPVAXpSbgTvADGICB2Tv565NDg=",id);
                        var DQIdbApEqTpZXF_query;
                        DQIdbApEqTpZXF_query=qCompressed(1.0,"&2a0$eJxlkV13ojAQhv/M7OX2GBDUSz6CZVXABG3pDSdCWrNVQkP8+vcN6nbPbm9ykpnM884788N3YHng6rJw6QZqrsSR15GS+2CwcMmgPymyoBYd22/E24FpIZuQaeahhfU9k19aTpENKYmnceLNyxBnOAlxEhR0AlKJN9GwXechA3YoA95ooS99lc8Afz3oEHA4xaajrei0VLfgGAKCvTxOE5OQLVdXybj2LYhrD1GEHlyI0OC8dlZ+Ln5v06dlaZ2E4mlr1D96m1dQDXSG8+CxxEke5wXl0L1zXW1vDcQ1rR6GcFo7z04dRy/alzv+qolDXDIiYzoC0VHNlM7JJKhuuhOIdBvavr/AY68Id8PSki0+a3WoOan6zr2s7C19USoQTadZU/GE7c3MAP1D61bJyHeemwGdT9+L0pZtxrTmqjG0IQRpVhDUr4BYBp6nWTpPp4W5Xgcq+H3Cf/4Qmwzvkbv+X7GfHCJ2Xm06reTSdo/JpESkIjXhpseOfCzlOHiNfXUhTjAy2pEX4P8IaGwQx9Ps8bDAx0P3slv3CLNe+oSzvLxWfNM1JhMnY663PJ9/0cFM9SZ9aWbNepMO0Gwe55/W1NTD",id);
                        skConstraint(sketch, "2Oyi1Spbp6S9.centerSnap0.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "2Oyi1Spbp6S9.centerSnap0", "externalEntity2" : qUnion([qCoEdge(SHMFtfmBhuAhOg_query, DQIdbApEqTpZXF_query)]) });
                    }
                    {
                        skConstraint(sketch, "2Oyi1Spbp6S9.centerSnap1", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "2Oyi1Spbp6S9.center", "localSecond" : "2Oyi1Spbp6S9.centerSnap0" });
                    }
                    {
                        var jkcliwlYEdQhVm_query;
                        jkcliwlYEdQhVm_query=qCompressed(1.0,"&3f9$eJyFklt3ojAUhf9M5rFdhhDUR8BgGQtqgk7tCytAKkyV0BBv8+sn6Optuuo8JnvnnO/skx8eBvOdUKcIswwUQlV7UQRKbl3H70UOgxYoqpZvs2q947qS9Yhr7sLI+qokp0YwiMCUhuMwdu/TEZmReERif8WGQKpqXdV8054LY8aBqHWlT90rjwPydmA2IKMxMTRl1WqpLpcD4FPiJuE0NoJshDq3DAvPAmHhQgbhrQMCflxkrVZyjpx9PEzhoVJi2pjuL92I50IFYBOS+HcpiZMwWTEB2meh8/ICEBYsv4WAl3mQ1dmSkIPT63Appg7t0wEd0ozmtKCC3UBknPCqal1V+9+oOWjpy1wO/KfQU6dvTYPxOvsjovJYbkqK/b4JLnB90vlYH1Qt01zphA79/JLP0OSzP0zudhHZ79rHzTKFsiFHrXaFoHmXsDtLuwrd4inslkwtiqjt2p8ZXgveCBDA3nGJF15S/S6nv+ap9UpntnFY4gdchMGj9mQmtZbbf0ax8GsclnOLgJbNNYMNNuJJX3NgYP5YqY0MxVmHTx/Gv7EgCHQzQp4XkYG7Gm3sM65lneftUYTeXpp0q7rVvM5FzLeCQOdTjO0i7nv4oe6x+/HzKkWymXGthapNjDbwp7PV15IU2QwCZJhR33RFg+8s9v8t+N3yrnwEjPGMO+78ePzJehPVAXpSbgTvADGICB2Tv565NDg=",id);
                        var MtEJeucQWKkSbu_query;
                        MtEJeucQWKkSbu_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaxUbstroQ36vN9_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$sRqQo8CfIBryR5R6R7R8S7$isStartTR9CcA1S11.9$FavwKHuMEvusZlV_1opExtrudeRcS8$CAP_EDGER1A1M2R2S5$ORDERS5$orderD0R5R6R7R8R9CcA1S11.9$FN5Pa6AQxxJS0Kr_3opBooleanRcS5$SPLIT",id);
                        skConstraint(sketch, "2Oyi1Spbp6S9.perimeterSnap0", { "constraintType" : ConstraintType.TANGENT, "index" : "0", "name" : "", "localFirst" : "2Oyi1Spbp6S9", "externalSecond" : qUnion([qCoEdge(jkcliwlYEdQhVm_query, MtEJeucQWKkSbu_query)]) });
                    }
                    {
                        var mZfPUdOdiWpJjM_query;
                        mZfPUdOdiWpJjM_query=qCompressed(1.0,"&471$eJx9k113ojAQhv9M9rI9BAjqJWC0bBUwQVt7wwmQFraW0BC/9tdvwNW2p6fekZk3M+88GX55CCy2XB7nDs1AwWW148VEijff0BFogqJq2VtWvWyZqkQ9Zoq5cG5+zyTHhlNogYgE0yB0Z+kYxzgc49Bf0xEQsnqparZpXagLI8oAr1Wljt0tjwF8OVAb4PEUay9l1SohT8Eh8Al2kyAKdUI0XPYtg8IzQVC4kEJ464AJOyyzVkmxsJxdOErhvpI8anT3927AvlAB6D1O/LsUh0mQrCkH7StXeXkyEBQ0B8PpS/aXz8tDuSkJIg4ZkCEdgKqlikmVkJGfnzqOdMfd/v5uO8e7bfu0WaVQNPig5LbgJO88u3HaDUNgh4yYOpREcTSLpmv92QOoeOs6HeqzhljE7iPo3JuMSEZyUhBO81sIWJlPsjpbYbx3jB90NzDTSng1a17NDn5yAFryvhBD/znw5JFAgyB/oN9s4vq4l0JbEyLQuQDoMn0xSKClK5rD/yV7DQP0AcfJWfUVg/3VxJn7DQcTaBxWaOkl1Z8yelik5gWQA/Yr9IiKYPKkPJEJpfpV/jyLyc+jmuzWAko01wQ22PBndU2BgF7uUn3M1jO4uIV6M1Uztjxvjofueryxe7vmqJ/XIFZ+uanxVnWrWJ3zkL3p3wnYX9atXYYDDz3WBp1NX9epJZqYKcVlrUnawI/i9anmifcnkpBY9mf2VveeZvYRsgpicZ2wDZ2w4XdrWqHtoA/J93fRBkMUM8ddHA6/qXEvO4OeEBvOOoMI0HgWJP8AcgBXOg==",id);
                        skConstraint(sketch, "LfvxuPZgnfmr.centerSnap0", { "constraintType" : ConstraintType.CONCENTRIC, "index" : "0", "name" : "", "localFirst" : "LfvxuPZgnfmr.center", "externalSecond" : qUnion([mZfPUdOdiWpJjM_query]) });
                    }
                    {
                        skConstraint(sketch, "EDjmZ2gWCoky", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "LfvxuPZgnfmr", "localSecond" : "2Oyi1Spbp6S9" });
                    }
                    {
                        var NeEzcdjkGcgvfu_query;
                        NeEzcdjkGcgvfu_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaxUbstroQ36vN9_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$sRqQo8CfIBryR5C7S4$FACER7R8R9CcA1S11.9$FavwKHuMEvusZlV_1opExtrudeRcSa$SWEPT_FACER1A1M2R2S5$ORDERS5$orderD0R5R14R7R8R9CcA1S11.9$FN5Pa6AQxxJS0Kr_3opBooleanRcS5$SPLIT",id);
                        var DOjZhHHVkUCDBq_query;
                        DOjZhHHVkUCDBq_query=qCompressed(1.0,"%B5$QueryM6Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaxUbstroQ36vN9_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$sRqQo8CfIBryR5R6R7R8S7$isStartTR9CcA1S11.9$FavwKHuMEvusZlV_1opExtrudeRcS8$CAP_EDGER1A1M2R2S5$ORDERS5$orderD0R5R6R7R8R9CcA1S11.9$FN5Pa6AQxxJS0Kr_3opBooleanRcS5$SPLIT",id);
                        skConstraint(sketch, "OduC6ALwcCuc", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "externalFirst" : qUnion([qCoEdge(NeEzcdjkGcgvfu_query, DOjZhHHVkUCDBq_query)]), "localSecond" : "2Oyi1Spbp6S9" });
                    }
                    skSetInitialGuess(sketch, initialGuessFw40KGQqg1pWFrz_2);
                    skSolve(sketch);
                }
            };
        try(features.Fw40KGQqg1pWFrz_2(id));
        features.F4ZtRkxz4WHFJPU_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var afGaFZmHnRMkve_query;
                    afGaFZmHnRMkve_query = qSketchRegion(id + "Fw40KGQqg1pWFrz_2", true);
                    var eBJRSAbYTfWpkf_query;
                    eBJRSAbYTfWpkf_query=qCompressed(1.0,"&1f7$eJx9kctygjAUhl8mXdYxqIhLLlEzFtCE2rEbJoFUMrUEQ1Dp0xdkpptOXZ7z/ef2nydvBnaN0G04o9ACuazZF5fHhhmpyoAZ5sLQ+kuSthIUTkBM8ApH7ksaoC2KAhT5B7oASsujLNmpdm1/3DVmQJRGmrav8hhAvwGdAhSsEOWgkLVRekg6wCfITXAcdUBVQt9H4tyzAM5dSCEc2WDJbq+8NlrtJvYlWqTwKrWIq276uT/n3igHdIMSf52iKMHJgQpQfwqTFcMCOKfZCAJWZEte8j1CV3vcr0umZEZsMicOYYSTjOT0GVqdEj6k1kM6/4dmoCbnnXL8D+zp9l+RszrybxEWt+JUkKlvd8Z5cXAYdD4fTFl0plyum3UToktTv5/2KVQVuhnd5ILw7gv0DW2TtC/8AWCioHk=",id);
                    annotation { "Feature Name" : "Extrude 9" }
                    extrude(context, id + "F4ZtRkxz4WHFJPU_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([afGaFZmHnRMkve_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([eBJRSAbYTfWpkf_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.F4ZtRkxz4WHFJPU_2(id));
        features.FqXpSaPwbTUIPjo_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFqXpSaPwbTUIPjo_2 = { "BAHUnLyYrUN0.bottom" : [0.0016471643040765487, 0.005250000000000002, 1.0, 0.0, -0.009147164304076544, 0.005852835695923448], "BAHUnLyYrUN0.top" : [0.0016471643040765487, 0.005050000000000002, 1.0, 0.0, -0.009147164304076544, 0.005852835695923448], "BAHUnLyYrUN0.left" : [-0.0075, 0.005150000000000002, 6.123233995736766E-17, -1.0, -9.99999999999994E-5, 1.0000000000000113E-4], "BAHUnLyYrUN0.right" : [0.0075, 0.005150000000000002, 6.123233995736766E-17, -1.0, -9.99999999999994E-5, 1.0000000000000113E-4], "bw7FxLcGAGN3" : [0.0, 0.005250000000000001] };
                    {
                    }
                    var sINccVrYWBzjgA_query;
                    sINccVrYWBzjgA_query=qCompressed(1.0,"&33a$eJx9UclyozAU/Jk3R1wWO0cMwqYScCJRlTgXCoEcqNgWi+yE+foRZjJrxTdJ3a/V3e/byoLHM+/HxKIMKt43F15FvTj6erBMbIp0qJqhOLLm9VzIRpzCQhY+SvT/kWxsOUUGbEm8jlP/Pg/xA05DnAY76oHom9fmVBwG31TCFi2An2Qjx2lqVQD+daEm4HCNlZu6GaTo50cXAoL9LN6mChAt769fxtVKh7jyEUVoYUPEXCMYYs7qR88J3Xz53vR826rfuyniVagCeoezYJPjNIuzHeUwvHFZ1rOBuKKlEjqOrp6+YbKPup4JKcVx8kwsYhOHuMQjjJSkIpxqyFgYIEV7AzfhwPfyBsEC1U0tiRU4KnzkB3giUQeagcqilxnxgnLO6IHazfrd2yTUx5LQKF+KFn/I/lxxUk4t+Q/5pDAtj6BpUUQnBjF9+28Dn4Iah2gpj+1z+fzREbtcjjn6aa1caMgE6ztj/VbfO2FX/pNB/2Rquqm4NtzG3S/x8jrddS93m2AUlyf+8rWSe1NpxgtQGCquIGJ/1KehPURhbST1/WFlPl32O3aNi/jvgZms6eXCUXUzIQ68OIl2NR9UyRYkmKzxD1Yt/C4=",id);
                    annotation { "Feature Name" : "Sketch 11" }
                    var sketch = newSketch(context, id + "FqXpSaPwbTUIPjo_2", { "sketchPlane" : qUnion([sINccVrYWBzjgA_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "BAHUnLyYrUN0.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "BAHUnLyYrUN0.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "BAHUnLyYrUN0.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "BAHUnLyYrUN0.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "bw7FxLcGAGN3", { "construction" : false, "index" : "0" });
                    {
                        var AMtCeYyoyEglQj_query;
                        AMtCeYyoyEglQj_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0tmpXcXxqR6c0y_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$5zbbrO2f7DqctopR4R5R6R7S7$isStartTR8CbA1S11.9$FDh3MhLlB4WvfYb_1opExtrudeRbS8$CAP_EDGE",id);
                        skConstraint(sketch, "BAHUnLyYrUN0.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.bottom.start", "externalSecond" : qUnion([AMtCeYyoyEglQj_query]) });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.top", "localSecond" : "BAHUnLyYrUN0.left" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.bottom", "localSecond" : "BAHUnLyYrUN0.top" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.left", "localSecond" : "BAHUnLyYrUN0.right" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.top" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.bottom.start", "localSecond" : "BAHUnLyYrUN0.left.start" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.bottom.end", "localSecond" : "BAHUnLyYrUN0.right.start" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.top.start", "localSecond" : "BAHUnLyYrUN0.left.end" });
                    }
                    {
                        skConstraint(sketch, "BAHUnLyYrUN0.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.top.end", "localSecond" : "BAHUnLyYrUN0.right.end" });
                    }
                    {
                        skConstraint(sketch, "JT1w9hvWLFBX", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -11.452768718573129, "labelDistance" : 2.5061832567085766E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "aGMcRfHnRZ1D", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "BAHUnLyYrUN0.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(15 * millimeter), 'expression' : "15 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6653234634952564, "labelDistance" : -0.0023556025674482855 * meter });
                    }
                    {
                        skConstraint(sketch, "bw7FxLcGAGN3.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localEntity1" : "bw7FxLcGAGN3", "localEntity2" : "BAHUnLyYrUN0.bottom" });
                    }
                    {
                        var cYwbigElJLPsSY_query;
                        cYwbigElJLPsSY_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "bSOnjwT8ujHA", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "externalFirst" : qUnion([cYwbigElJLPsSY_query]), "localSecond" : "bw7FxLcGAGN3" });
                    }
                    skSetInitialGuess(sketch, initialGuessFqXpSaPwbTUIPjo_2);
                    skSolve(sketch);
                }
            };
        try(features.FqXpSaPwbTUIPjo_2(id));
        features.Fv4uTVKa19377vR_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var knvtWDUlOJHTxW_query;
                    knvtWDUlOJHTxW_query = qSketchRegion(id + "FqXpSaPwbTUIPjo_2", true);
                    annotation { "Feature Name" : "Extrude 10" }
                    extrude(context, id + "Fv4uTVKa19377vR_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([knvtWDUlOJHTxW_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fv4uTVKa19377vR_2(id));
        features.FTvO59VjCtnX0ll_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var RtdjRaJAqHINub_query;
                    RtdjRaJAqHINub_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OPII2pGBZrEtpyYIKmmVYIQbPn3BZnppTMed7/d7/XkOfDSyKrdOQxZkKtaXDJ1bIRRugiEES7aWf8R3paSoQlElKxI6G7TAMc4DHDoJ2wBulJHVYhz7dr+uCMWIAujTNt/eQLw38BswMEKswxOqja6GpZz8Cl2OYnCDtClrO6SJPcsILmLGEKjKSyv7yUT8XfG9yT+1Kn1rSoZlZ36tY9zJ8qBbTD31ykOOeEJk1B/SXM4DQZIzg4dkeeu98W2Tap9OM60MfrSe6Y2deiUzuicCprRA83ZM7JGEzC6fIDbcJYf5sGBA103J0Ntf9qF96IgGY78bAi2gOXNbvjrRqDFZDa70dTSJf4xVZNLmnVNsjcc87R//AU7OY7H",id);
                    var TOgBKDxJmQhAsr_query;
                    TOgBKDxJmQhAsr_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Mirror 1" }
                    mirror(context, id + "FTvO59VjCtnX0ll_3", { "patternType" : MirrorType.PART, "operationType" : NewBodyOperationType.NEW, "entities" : qUnion([RtdjRaJAqHINub_query]), "faces" : qUnion([]), "instanceFunction" : try(featureList({})), "mirrorPlane" : qUnion([TOgBKDxJmQhAsr_query]), "defaultScope" : false, "booleanScope" : qUnion([]), "fullFeaturePattern" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FTvO59VjCtnX0ll_3(id));
        features.FsSv9dt4dpFqRB3_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var EZHEiGudvkarsZ_query;
                    EZHEiGudvkarsZ_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2D4OPII2pGBZrEtpyYIKmmVYIQbPn3BZnppTMed7/d7/XkOfDSyKrdOQxZkKtaXDJ1bIRRugiEES7aWf8R3paSoQlElKxI6G7TAMc4DHDoJ2wBulJHVYhz7dr+uCMWIAujTNt/eQLw38BswMEKswxOqja6GpZz8Cl2OYnCDtClrO6SJPcsILmLGEKjKSyv7yUT8XfG9yT+1Kn1rSoZlZ36tY9zJ8qBbTD31ykOOeEJk1B/SXM4DQZIzg4dkeeu98W2Tap9OM60MfrSe6Y2deiUzuicCprRA83ZM7JGEzC6fIDbcJYf5sGBA103J0Ntf9qF96IgGY78bAi2gOXNbvjrRqDFZDa70dTSJf4xVZNLmnVNsjcc87R//AU7OY7H",id);
                    var ZgWzxQgAYIwrdn_query;
                    ZgWzxQgAYIwrdn_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCKrzaMkxDxciaBJsF8gpcmJDDW0cHLfQv8dtJCSExHF3dmZ3Zi+SEB720hxXc9qCkEYdpFgavUtnq5AiD4Qa+a5Vr3tule4zbnmMVt5fhB0HSZEPJclv8iK+bzJc4SLDRVrTCLRRr6rn2zEOzsIcZG+VPZ5YCQf8U9AAcHaD3S0bNVptpuY1pATHLC8LB+hBmvPKXCQe5CJGFKGrOSw/ngfKq8+WrfPqTTfepzKyHNz2j5PBs5AAeodZetvgguWsphLGd2m7zXRALmjnhJL4dt3fH2uzLmattnYKg4RkThbkmkSkJR0RRNJL5F/5YPXwDx7AVr7YfwZCcNlsLAnThTOflFk9DaXdZCyC5SHYs8c7jiJ/sTiQxtMD/rJmLyTpXJL0CVesORNDgviJTTtQ/Wh538mC79xfAP0SZIcyjB7fUts/z7bbxtdDxa2VpneCAaRlVX8DkA2tGA==",id);
                    var CsWIRwCybGEGXy_query;
                    CsWIRwCybGEGXy_query=qCompressed(1.0,"&1f7$eJx9kctygjAUhl8mXdYxqIhLLlEzFtCE2rEbJoFUMrUEQ1Dp0xdkpptOXZ7z/ef2nydvBnaN0G04o9ACuazZF5fHhhmpyoAZ5sLQ+kuSthIUTkBM8ApH7ksaoC2KAhT5B7oASsujLNmpdm1/3DVmQJRGmrav8hhAvwGdAhSsEOWgkLVRekg6wCfITXAcdUBVQt9H4tyzAM5dSCEc2WDJbq+8NlrtJvYlWqTwKrWIq276uT/n3igHdIMSf52iKMHJgQpQfwqTFcMCOKfZCAJWZEte8j1CV3vcr0umZEZsMicOYYSTjOT0GVqdEj6k1kM6/4dmoCbnnXL8D+zp9l+RszrybxEWt+JUkKlvd8Z5cXAYdD4fTFl0plyum3UToktTv5/2KVQVuhnd5ILw7gv0DW2TtC/8AWCioHk=",id);
                    annotation { "Feature Name" : "Boolean 2" }
                    booleanBodies(context, id + "FsSv9dt4dpFqRB3_3", { "operationType" : BooleanOperationType.SUBTRACTION, "tools" : qUnion([EZHEiGudvkarsZ_query, ZgWzxQgAYIwrdn_query]), "targets" : qUnion([CsWIRwCybGEGXy_query]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FsSv9dt4dpFqRB3_3(id));
        return context;
    }, millimeter, {});
