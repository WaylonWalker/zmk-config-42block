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
        features.FexC63foQV1Y4Bj_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var jTTYOEhGPnAOEi_query;
                    jTTYOEhGPnAOEi_query=qCompressed(1.0,"&524$eJylVF1zojAU/TPZRx2CIPDIR6hYBU3YuvTFiSTWWAEb47b66zfqrmttZ9zZPpCBe+459869J3wLbDDecrkb2gSagIkNrWbiaUuVaOqIKurDofkRyXdrTmAHZDi5S1J/MI3QCKURSsOCeKCR4knUdLXxzdAY2tg4iGBIXJBno2yQ3RX6lddKKME3fveURWaAcSl+chbLpjpG6Clpd6gWUIDOH8QCKLpDmrIQG9XIU9AFIUZ+nmSpBpo1l8dWExaYIGE+JBC2uyB+4ZnV75PdouqN35opfBWSZ2vd9cthDEchBsg9ysPeFKV5kheEg80zV+Xi1EDCSKmFJs2P1yXBJVx17FmjVFNhB7vYwxTPQq7LteZtB4hqLUWtMCcOSIYjnKR5BH+PpXs8zyTMMMdzDA3Sgna7A1SzvgChpVFoR61/YltgxefqIx3D8ha9bMO2B2jwVhjeo6f3FRtzsVpx5cvyM0HntmDLNPQDwcAs84d4mMQZXX5RqpjIffKw9eyq4J9KYSf0tE1iP0TvsUtHYgvbf/x3XfW4Q22ZFjRA3GFs4EgT1WO5fRRTeNEQ7AK5Zwo9ju/TWt5fm8B0dYoLbky/Y523Z1JNmIFL0L0xn2s2+0/23/E2PfV9FtDtaBlVX9Uibr82nnvGYj/Yf1VLWQziuaLJy87+VEsHO/AqenJCkEXF+83qn8EwoKnVqzeptZ044yls1oNmfritFJAJGuXTA+sXpQqE6Q==",id);
                    annotation { "Feature Name" : "Derived 1" }
                    importDerived(context, id + "FexC63foQV1Y4Bj_0", { "newUI" : true, "partStudio" : { "buildFunction" : e9fd526499fcf3260da65418c::mf457e7283d56b5622300bcda::build, "configuration" : {}, "partQuery" : qUnion([jTTYOEhGPnAOEi_query]) } as PartStudioData, "preserveActiveSheetMetal" : false, "location" : qUnion([]), "placement" : DerivedPlacementType.AT_ORIGIN, "mateConnectorIndex" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "mateConnectorId" : { 'value' : try(0), 'expression' : "0" }.value, "mateConnectorIndexInFeature" : { 'value' : try(roundWithinTolerance(-1)), 'expression' : "-1" }.value, "includeMateConnectors" : true, "includeProperties" : true, "parts" : qUnion([]), "buildFunction" : function()
                                {
                                }, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FexC63foQV1Y4Bj_0(id));
        features.FblaMjzdV2ngu5H_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qKIxKDjeflCltt_query;
                    qKIxKDjeflCltt_query=qCompressed(1.0,"&60f$eJyllF1zojAUhv9M9mZnYAgfopd8VloBTWgtvXEihIorhMa4rf76jdpt7cfUne0FE8iZ85w357zkh2uByYbybWzjOSgpr3/TMuSs8bS4hzRHl6uFoQ7Kek2aeX2/IaJmrU8EcWCsf4xk247iPsjScTpKL3L5SltRi5qund6RhrQDkxwD232CS0Dw8oFNEPgXgZSzqNeC8e0z0kOBk0VpIgOso/xQLSpdHUSlAzGEqq1C1VLlSw+E9MnrGRWb3MDcdJcz7flkPxvK72n4QFPz8hJvF81w8sRm8LHmNO3wADzsW3GoVwJ8FWTecBYkWZTlmIL1LyqKxVFnVOJClpmy28clRgVcGdacCcEaZKEeslEfDbxCqlJKVaGqUqkK1OQjNYK66XjdClRgG0TxGEVJ5sPTzrwi0BwVqEQUK9BWDSBYdxKDugxCw1f+JdkEK1qJj9kIkjPZhWzqABD3KdcGdwM51VCr6tWKCocXn/GsszxF1+VjgJFeZDdhHIUpWX6PlE/5LrrZDKwmp5+SkOXZ0lah4wVvYwc03DsZ6chA5luPfjVMOUtFmj80ynJkcz1oJ3xzV8/gqzjYB3xXiuBucpW0/OpLZ+hErgScmYmh/x2pvueX4DTWO9O2d8nV/yW/Np0NxfXcJZvx0m++icL9y1b7NdQWu9HumyhhlhBVgkQPW+tTlNzUq/e7RwNgaIAURRdR4oxmfjAOEj9IvFxeC4zX93VLVmtkwWcvuamff+ENeQXFLknMYbtOzM3Unswg60as2v/3BOBpMM5mB8SxtuZAeTZTirNOTdKT90V6qN0xeWekncy2gH8dx/lRbnCbBeit3BcGLkDdrgVpC5qQhmII4InYSv7VrBsTIShvJdYEXjrO/wAGcsFO",id);
                    annotation { "Feature Name" : "Transform 1" }
                    transform(context, id + "FblaMjzdV2ngu5H_1", { "entities" : qUnion([qKIxKDjeflCltt_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(16 * millimeter), 'expression' : "16 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FblaMjzdV2ngu5H_1(id));
        features.FCOVtak9a48jna3_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFCOVtak9a48jna3_1 = { "TAmF0CVPAYXX" : [0.0, 0.0, 1.0, 0.0, 0.009000000000000001, -1.0] };
                    {
                    }
                    var NMeWqcxUjqWYqC_query;
                    NMeWqcxUjqWYqC_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FCOVtak9a48jna3_1", { "sketchPlane" : qUnion([NMeWqcxUjqWYqC_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                    skCircle(sketch, "TAmF0CVPAYXX", { "construction" : false, "index" : "1" });
                    {
                        var oSDkJhGZudLVdQ_query;
                        oSDkJhGZudLVdQ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "TAmF0CVPAYXX.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "TAmF0CVPAYXX.center", "externalSecond" : qUnion([oSDkJhGZudLVdQ_query]) });
                    }
                    {
                        skConstraint(sketch, "eMgDmQ3Aa5GI", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "TAmF0CVPAYXX", "length" : { 'value' : try(18 * millimeter), 'expression' : "18 mm" }.value, "labelRatio" : 1.326861336095266, "labelAngle" : -0.3807418412063315 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFCOVtak9a48jna3_1);
                    skSolve(sketch);
                }
            };
        try(features.FCOVtak9a48jna3_1(id));
        features.F7p6VmCKUFTTns9_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var nlijjJjDgufTzM_query;
                    nlijjJjDgufTzM_query = qSketchRegion(id + "FCOVtak9a48jna3_1", true);
                    var RkLZCGJKmDjZqv_query;
                    RkLZCGJKmDjZqv_query=qCompressed(1.0,"&60f$eJyllF1zojAUhv9M9mZnYAgfopd8VloBTWgtvXEihIorhMa4rf76jdpt7cfUne0FE8iZ85w357zkh2uByYbybWzjOSgpr3/TMuSs8bS4hzRHl6uFoQ7Kek2aeX2/IaJmrU8EcWCsf4xk247iPsjScTpKL3L5SltRi5qund6RhrQDkxwD232CS0Dw8oFNEPgXgZSzqNeC8e0z0kOBk0VpIgOso/xQLSpdHUSlAzGEqq1C1VLlSw+E9MnrGRWb3MDcdJcz7flkPxvK72n4QFPz8hJvF81w8sRm8LHmNO3wADzsW3GoVwJ8FWTecBYkWZTlmIL1LyqKxVFnVOJClpmy28clRgVcGdacCcEaZKEeslEfDbxCqlJKVaGqUqkK1OQjNYK66XjdClRgG0TxGEVJ5sPTzrwi0BwVqEQUK9BWDSBYdxKDugxCw1f+JdkEK1qJj9kIkjPZhWzqABD3KdcGdwM51VCr6tWKCocXn/GsszxF1+VjgJFeZDdhHIUpWX6PlE/5LrrZDKwmp5+SkOXZ0lah4wVvYwc03DsZ6chA5luPfjVMOUtFmj80ynJkcz1oJ3xzV8/gqzjYB3xXiuBucpW0/OpLZ+hErgScmYmh/x2pvueX4DTWO9O2d8nV/yW/Np0NxfXcJZvx0m++icL9y1b7NdQWu9HumyhhlhBVgkQPW+tTlNzUq/e7RwNgaIAURRdR4oxmfjAOEj9IvFxeC4zX93VLVmtkwWcvuamff+ENeQXFLknMYbtOzM3Unswg60as2v/3BOBpMM5mB8SxtuZAeTZTirNOTdKT90V6qN0xeWekncy2gH8dx/lRbnCbBeit3BcGLkDdrgVpC5qQhmII4InYSv7VrBsTIShvJdYEXjrO/wAGcsFO",id);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "F7p6VmCKUFTTns9_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([nlijjJjDgufTzM_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(20 * millimeter), 'expression' : "20 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([RkLZCGJKmDjZqv_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.F7p6VmCKUFTTns9_1(id));
        features.FuXCOGsLng0WF6M_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var FjLIeAYTNGRbaB_query;
                    FjLIeAYTNGRbaB_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCOVtak9a48jna3_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$TAmF0CVPAYXXR4R5R6R7S7$isStartFR8CbA1S11.9$F7p6VmCKUFTTns9_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FuXCOGsLng0WF6M_2", { "entities" : qUnion([FjLIeAYTNGRbaB_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FuXCOGsLng0WF6M_2(id));
        features.FvjRQhoiIi0T8iK_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var eICWDLGKmqESqy_query;
                    eICWDLGKmqESqy_query=qCompressed(1.0,"&60f$eJyllF1zojAUhv9M9mZnYAgfopd8VloBTWgtvXEihIorhMa4rf76jdpt7cfUne0FE8iZ85w357zkh2uByYbybWzjOSgpr3/TMuSs8bS4hzRHl6uFoQ7Kek2aeX2/IaJmrU8EcWCsf4xk247iPsjScTpKL3L5SltRi5qund6RhrQDkxwD232CS0Dw8oFNEPgXgZSzqNeC8e0z0kOBk0VpIgOso/xQLSpdHUSlAzGEqq1C1VLlSw+E9MnrGRWb3MDcdJcz7flkPxvK72n4QFPz8hJvF81w8sRm8LHmNO3wADzsW3GoVwJ8FWTecBYkWZTlmIL1LyqKxVFnVOJClpmy28clRgVcGdacCcEaZKEeslEfDbxCqlJKVaGqUqkK1OQjNYK66XjdClRgG0TxGEVJ5sPTzrwi0BwVqEQUK9BWDSBYdxKDugxCw1f+JdkEK1qJj9kIkjPZhWzqABD3KdcGdwM51VCr6tWKCocXn/GsszxF1+VjgJFeZDdhHIUpWX6PlE/5LrrZDKwmp5+SkOXZ0lah4wVvYwc03DsZ6chA5luPfjVMOUtFmj80ynJkcz1oJ3xzV8/gqzjYB3xXiuBucpW0/OpLZ+hErgScmYmh/x2pvueX4DTWO9O2d8nV/yW/Np0NxfXcJZvx0m++icL9y1b7NdQWu9HumyhhlhBVgkQPW+tTlNzUq/e7RwNgaIAURRdR4oxmfjAOEj9IvFxeC4zX93VLVmtkwWcvuamff+ENeQXFLknMYbtOzM3Unswg60as2v/3BOBpMM5mB8SxtuZAeTZTirNOTdKT90V6qN0xeWekncy2gH8dx/lRbnCbBeit3BcGLkDdrgVpC5qQhmII4InYSv7VrBsTIShvJdYEXjrO/wAGcsFO",id);
                    var chLfpGznGuzeRV_query;
                    chLfpGznGuzeRV_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCOVtak9a48jna3_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$TAmF0CVPAYXXR4C6S4$BODYR6R7R8CbA1S11.9$F7p6VmCKUFTTns9_1opExtrudeRbSa$SWEPT_BODY",id);
                    annotation { "Feature Name" : "Boolean 1" }
                    booleanBodies(context, id + "FvjRQhoiIi0T8iK_2", { "operationType" : BooleanOperationType.SUBTRACTION, "tools" : qUnion([eICWDLGKmqESqy_query]), "targets" : qUnion([chLfpGznGuzeRV_query]), "offset" : true, "offsetAll" : true, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FvjRQhoiIi0T8iK_2(id));
        features.FUQ8FLSyACusvJw_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var kndTbTKzXhiLRE_query;
                    kndTbTKzXhiLRE_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUD5Ty2DjW7K6AgG9NiK3he/H1owgwmQy/8AyVO6qI=",id);
                    var hHUZMedITldonD_query;
                    hHUZMedITldonD_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUDfB5bh5rdFVCQjWmxFTwv/j40YQaToRf+ASWF6qM=",id);
                    var wQcetpSdoJbHgQ_query;
                    wQcetpSdoJbHgQ_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUDch5bh5rdFVCQjWmxFTwv/j40YQaToRf+ASW86qQ=",id);
                    var gBljSTUcfIPoXN_query;
                    gBljSTUcfIPoXN_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUD9Ty2DjW7K6AgG9NiK3he/H1owgwmQy/8AyXz6qU=",id);
                    var rjJwDWvaNIHijv_query;
                    rjJwDWvaNIHijv_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUD5Ty2DjW7K6AgG9NiK3he/H1owgwmQy/8AyVO6qI=",id);
                    var tvHLskrgtibngt_query;
                    tvHLskrgtibngt_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUDfB5bh5rdFVCQjWmxFTwv/j40YQaToRf+ASWF6qM=",id);
                    var MXISopvaFHDbWF_query;
                    MXISopvaFHDbWF_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUDch5bh5rdFVCQjWmxFTwv/j40YQaToRf+ASW86qQ=",id);
                    var WdCrxQqEylVHyX_query;
                    WdCrxQqEylVHyX_query=qCompressed(1.0,"&a37$eJydVl1zqkwM/jP73rwzOuzCglwiQkurogu12htnhaVi5aO4nlP760/AntZ6ip3pjCCa5MmTZEPyX5+i6V5Uh5EerFAsqvSXiN2qyGxlRANMUJzueLZKH/dcpkU+4JJbeET+lYSHUgRYRT7zrryxNVwOnIkzHjhjexGYqKjSxzTn252FG2CORC5Teait+hw57z8CDTmDKwe4rNOdLKrjnz1kM8cKPX8MgqIUVePSi/sEebGFA4y7OnJtfyb5k8m13ibn6hL/Tivhl+D9uQ6wAYpRcOuE9vXSGYdeuAgE2j0JGa2PBLw4iFBoZa5izybWYj5n1DaAUd8fLJjBesy0o6M3E7lGqc8y+/bODcN8Zy5xUTovstrHgkUQXnDvTMJlY4gtMiKMQBChP/GH/tUCHpvwU3HMh84UuBvNXQ+wcloHJ34ELVKLKFMs0nxTpn/mY3Rxl3bhoSOQK15sXU2K6QwvtP5mqbyh/Z+J6lG4z8LXbm6Cwzq7nr4US8wiFjMRRJDB+2L+exOwCG9VuiqkPJ6CD28Mx+/adQ6GJApn7shzfb5RknS7FdKqoiZpOpo5LHTmJzQ7OOp2cAyXgCvpdojSNVCalVWaS0iaibxx6LDAscO/wTKctDPoEB0uA/H+y0IxH0xIrguaRH1TJRRUif514j6AOoR0VSSL8ntPi/vq1ZvtTZotxAVPjMTfY1lOnu70h5A+bekPWWtoKxLJCL7ERTUYSX7ogCJo2zV4MC96iJmqtipACU/ga1FgIG80YVDsNw0Sn2kwjbyJgH2r6IKV2ipqQmkR4XbReQzvoi8b8vykv/WlGsdDoyJOPq32D+lJ53WIiqrXWDoP09txXt2e1USL/jk9xbW8W/X5frIZZCep/7rPVA42HH2umia+9xL0bnLl6VpZvw5fTwtM1UtH6B2oo9ZQCfreUakEdw/2Y3z/qssLjhjl32NJLcYskdx7PtCfklYpYlS5xETXGI1+DG8AvH4RnjO93T8U7wS7Eb0fVcpbRTXnNlG7VRNmi0hpF+ntvr6wgiGJ6yHJVKZZuHlpwFsBuv/4coGuhe6ELqwD53UgNeGoIaA3gM2cdi3budyGsCWM+nysXee7sba/N6b13B4WiTwZ2g3KkY/SjOc6bVg7AdZhbvnNRlMWMLv8EqwpGtyNRguY87AEOXMYZJ+XIMAwVjUGrBhpvpM8j8SYZ7AzIfyJr4DBWpQTLqWocgDWkO1PPsxZDz7mx+SH0ChE9WvDpusi9VIl7KW3S1IkyU7IUGRlv4gPkONe1CwhFBa0AQxZCisZ7AUD9Ty2DjW7K6AgG9NiK3he/H1owgwmQy/8AyXz6qU=",id);
                    annotation { "Feature Name" : "Delete part 1" }
                    deleteBodies(context, id + "FUQ8FLSyACusvJw_2", { "compositePartOption" : CompositePartDeleteOptions.DELETE, "entities" : qUnion([kndTbTKzXhiLRE_query, hHUZMedITldonD_query, wQcetpSdoJbHgQ_query, gBljSTUcfIPoXN_query]), "nonCompositeEntities" : qUnion([rjJwDWvaNIHijv_query, tvHLskrgtibngt_query, MXISopvaFHDbWF_query, WdCrxQqEylVHyX_query]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FUQ8FLSyACusvJw_2(id));
        features.F8E3yHOAIWZSS5G_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF8E3yHOAIWZSS5G_2 = { "TNEX56KhC2LS.0" : [0.0, 1.6532731788489269E-19, 1.0, 0.0, 0.0025, -1.0] };
                    {
                    }
                    var kVntypWfcVQeiY_query;
                    kVntypWfcVQeiY_query=qCompressed(1.0,"&444$eJyVUl2PojAU/TPdl00klC/lEaHMEkfQW8YMT6RCdeooZaE647/fyrirm9lsMi9N4d5z7rk959vURcsj785zl65RzTtx4nXcyUNozj0w9Tn+OCk278sxq3gfeLriDnWXMsQbJdQ5P7d8yhD580EdRKIHoulfRK9k9/FzgkIgQZ5kqS7IlndMCdkk9dRCSR1girExNrDhGvrioZi/h569kcsVLpzprjSvUr4feLflsXfev22FRWevHvSyNN9Ex7OW+ujnZbVhXo3ojOThj5KkeZIXlKP+lavq5UNnUtMKQaL4/pG24DEAC2xwwAUv9LWaETNGa2NUGaPaGHFjjMSh7USjwKdjlMwXkKT57S1uYJiADwzWtNJLnFwxjV/byJyFzloqJQ93jRvdiM3/cozwxLCRku3XYBX6me0g7UjoHgv5VezCVf7Z2eeFP3/4Kna/Sk7RevW+XJneJyzFFqpFzw5rsT0O5kdMsQDPrc+VwUFsowyShyQNHsuILEgakTQstMmyE1vRsL3OI9SAbcAeYD2iArwBK3R0AOMgJJfp2i3RU8U6lf/DWR01H8Vvz3VrT047/mQ5blOasiXvqjvWXJutUxssyoHNsi5awQyw3t+5zplmUXEXG08nJRvUtVKnJWs1hYuip/m8AMu+bESecwJ/b6RfyvIHsRUSTa9YU/GUHfQDIHwnutJaZbtgSvGu0bwOCrPFDQz2BGz/2q8X48bItlB82sHyRYpEmPlEzEpLbjY9Vzk/tFNZn7UxdnWjuA6zXWOth6mhSe45a+TvywD4BRUCS0M=",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "F8E3yHOAIWZSS5G_2", { "sketchPlane" : qUnion([kVntypWfcVQeiY_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                    skCircle(sketch, "TNEX56KhC2LS.0", { "construction" : false, "index" : "1" });
                    {
                        var nGlJWewUwQLXvu_query;
                        nGlJWewUwQLXvu_query=qCompressed(1.0,"&368$eJx1kt1ymzAQhV9GvemMGcSfnUsbi5RJAGdFOvEVI1vCUYIRBSWx+/RdY6dJp+2NRmi1Z8/5xJdFSO5eVH/MQr4hUvX6VcmkN/vYzSJwcZ2Oa4TVTaNaea7O6anCqfu5hcmdGsZKOPaEXBDVWm2P5bFTC0HY7w8eELa8Zij6qAdr+vPhjMTA5mVa5FgwneqF1aZN5cIjqZxTTqkzdagTOriJSKIOceTX5u47XQeLp8q9WPm6V/1OJdGxedtpj988RzCYyn3TvSo6fkV+nOKO8yThN6yMv1UsL9NyzRUZnpXdPp59ppJvCaRWNbe8g0gA+BBACBFMY4FuJhtnsnUm0pkoZ1I7U6L3Xa9bC4JPSZqtIM1LTj0i9SD2G717GdMshcXmzPu7MlqiPikgvU7z+W21ZCuWL1ker9G16fVOt6JBwKDeneAgPXArelv+wxRSuiLJ24Ps/Nnrk7r3grCtXNOxg+1fpEKfCHy+qk4vATQAKsCPQ3yaZB6z/wRFzRlJgoPOvIMLYH/mNas80yW6adQpuiCLW3RdjRo0OEUFd/wpgov6oliuP6lHSK4Yw3UG6RUdioRkeZ9la6DhCQh7KBn8CQQBeHQksCW6HaxotyoXe+RH6CfXEgGYbiWsVX2LugGJi9VHM3g1+O7lPibDd/Rqkrw+wd2j0al2y5m+wXR1PShbqn23MPIISMn/kLgM8z1ng8PseMk0SrTmfTM2/AK94BFN",id);
                        var UqfXerWJXUEoaz_query;
                        UqfXerWJXUEoaz_query=qCompressed(1.0,"&501$eJyVU11z2jAQ/DPqS2fwWP4CHrGxUw/BwNlhwhMjW4KIGMs1gkB/fQ+HENqkncmLRvbd3u3drr75LpntRXMau2lOuGjkQfCoUdvAHHtg4tltTw+jeSkq/hod0HMkpeYtJORrsWsjbotxU0ZEpaU+Zada+IyE14/UIeHwLsSiT3KnVfP6s0cCCAdZPEkwoGrRMC1VFXPfIjEf0JRSo2tQwzXw4pFIHAPPXqnZnC4cf7M0L1S+b0WzFpF3Kl/W0kpHzx7s1NJ8kY2Y1Gmf/DyP2/bjJB2FWfBjGSZZnC1SQXbPQhdPrzxjnhYEYi3K+7QGjwHY4IALHnQDhmw6udEpjA43OsLorIwukdu6kZUGlnZJPJ5CnGQptQiXO7bN5XrfTjNkGsFj62OkpURtMoH4Lk4G98thOA2TYZgEC2StGrmWFStxwSDemGAjuUs1a3T2CSncUp9EL4+8tnuHjXiwHLdamqoOj7rZc4E8ceGD6fKixEXeuNLqU3kjVqC8HlDrXeH3lUAfGORQpAVKc3ClHz3XQ3MUOLnSWm1vEqmJmZT+t0jHcgybaFV/EVeQn5MNJE0YuPuF+jJ46ur+ySmzRX9892VwOY8Pw3x+nM1N7yMYqHOWHagLFHfYxUUKsBywumAxsDjYJtiBiw8jGgRhi6V5dsbzq1Bt5N8mRL17JHKOcmwdTQD9K1mFS0vVkSxLcbYlI/49OqoV/I2P2WrtXHr7k+HiprqHrp60xqsVOntSYxGXDB/G4wUOcjZr+JiF8KdZr+YsiKx2mlWFSNgWrU3oDWmO3lT1lGktmgrLOiSYTK9YcLrg9C7pOBe+MJuR6LCB2ZOSsTSznhzhbKvVTuhMbGtf8RPu2cn/3o/NjRxb6TZHlYJV6u3S5v8GOSaHAQ==",id);
                        skConstraint(sketch, "TNEX56KhC2LS.0.project", { "constraintType" : ConstraintType.PROJECTED, "index" : "1", "name" : "", "projectionType" : SketchProjectionType.USE, "localFirst" : "TNEX56KhC2LS.0", "externalSecond" : qUnion([qCoEdge(nGlJWewUwQLXvu_query, UqfXerWJXUEoaz_query)]), "sketchToolType" : SketchToolType.USE });
                    }
                    skSetInitialGuess(sketch, initialGuessF8E3yHOAIWZSS5G_2);
                    skSolve(sketch);
                }
            };
        try(features.F8E3yHOAIWZSS5G_2(id));
        features.FHc0lt153aNMYuN_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CAUNGohvLbCdJF_query;
                    CAUNGohvLbCdJF_query = qSketchRegion(id + "F8E3yHOAIWZSS5G_2", true);
                    var RmzPRRFBccHYYQ_query;
                    RmzPRRFBccHYYQ_query=qCompressed(1.0,"&f51$eJytVltzqjoU/jM5L2dGh0AI8IgKLdsLGqitvjhcQotVoIht9defBWq1VrRzZs+IQdeXdc1a+f5pyWi05vmmTx0fhTyP33lo5umyLfRlB4sojFfe0o+f114Rp0nHKzwd98WfEneTcQdLyGbWnTXQe7OOMTQGHWPQnjgaSvP4OU68xUrHlWIP8aSIi025q+Uh4+uHQ5DRuTPAl5d4VaT57k8VtZmhu5Y9AEGa8bwyaYUtEVmhjh2MmxSZbXtceK+aR9R54kkz/BHn3M7A+lsZYKUoRE7XcNv3M2PgWu7E4Wj1yovgZeeAFToBcvWlKbTHQ33y9MTktgIetezOhClMZVo72FnTkKlkdLxsdx9M101W2gynmfFZ5OuQswDCcx6NoTurNuIyYUyEIFx7aPfsuwm8VuHHfKVTyAdlmGFpb8zU20ZpzFFQvHIKLy9cpjFMQS2kQR/OSkC1SYBvpfqmByNMYkTH5V8ykxn97rTSxE25CS8Njkz+2aZSlI7GeEJa85mwL/2/S54/c/ON2+TPH2fzsrwffaYzzAIWMu4EkObH9Olj7rAALyTZT4tid1SO1pgo7NENkTQlVKTZNQBBCx4V1xAygsPzUgsJmmU5dCOJV3Tqyq8LWYjixYIXeh7U72mIHJ4Iea3PiaBNNaiMeRvdEwN3bPYt0/bmt9GTx3xrjdeavJzwCxVpYIDhCKACPPhQGCkMe0ouGskoX0/jk9Q3RMjENiyM6ag7SPLumQOSeMiZpAFWQdfl2g25Xys/BpgJzsO0/Rw+bul5eS6g0/viwW956+G8c35kLqAd9U8ivN4LL9ve9ja6ICFmUeFZb5sSif2qgzhKo2jFi3KemV7Aq+FDHSycDjojfIY2FHc9I+jQRPDhVTNSNDaYazxdKVpDFJvQqMssj5MCWlRD1sA1mGO03W8KA/CKaPsAiA8BkOAIIEwSbgBE7yqAVj5fBdwwod5yUr3mQxnksUKlCOaX1R8ySMcBQc4QTP7aTOtFar3IqxcF9SJeK6oydFEE8UtQpNMUXz4OktJsEA19Tx1sJd+ST5UzAFQnuAEg4lWA+t27i4DrJrxbTnrXfCiDPCavEh3zSutFar3IqxcF9SJeKyJCvUj8KYJLmRyHSf3QBubRb3kDcp+sBmT9qIxKLtBLo+KECFSXeq0GBZnDqMijx0ibRh9xz56Jaea88MUCVPjINk3H2OvY3fNCNcnKhGNy4hwFTXbFtLIUxpGdwXYZdR76/QnwDyBnxhPMpu/k7DgtAxQnq8JLAj7wlsDlED71GLwFGpcNvaLgeQKKCWrbw8lJfgAuHskGbJFDZL7P2eglja1YcNW4C3FVA9nly6yVhhvIsyafcRnlbD6Xg3tPG79YDgZC5OkUDqUcdnC58E6jWiOmhbBS8MQvV2m/ElhPfD109ylvYp5yROCgZF1qefviEE6CJvyIlGmk8v+CQL0UWEmw/QVPwl1c+5Cgs34SuN+zhW64Hb+1ZNL13c8H48gWkKlN5oMh2zzw6eroIaEHs5VRohx+Mh/fMNig8mG0Vb3hk1/0BvBkUfigweLTzwjjvV7ZG4y/p4t34MlMFW/paFANeKuG/DRdcC9J4dhUL7vMQ4VoqUY5i+b3+aObxcdzLDrdV8pW6eyLxCFmFXzRczJGPXYzM9FpZk4LyYLfZKmBYYZ8PIWZpL7P+YNI5KTyRBVvWVYksA40iIa7K+ebdbEs6q8cUOG44Ht7yt21+q5sg6IcQGbFoqsh1urBtNgPoL/SCnDgAuGsnUWmApifdimQunKCOcOe5f4Fy6X2/6flfNI2qND0q7QX1Sg7nEku/Ae1B1Pf",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FHc0lt153aNMYuN_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([CAUNGohvLbCdJF_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([RmzPRRFBccHYYQ_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FHc0lt153aNMYuN_2(id));
        features.FahXcprDRGHGTxC_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFahXcprDRGHGTxC_2 = { "XEkQbvcAPwxL.cCircle" : [0.0, 0.0, 0.9817888913801885, 0.189975189860309, 0.0035000000000000014, -1.0], "XEkQbvcAPwxL.seed" : [0.001750000000000001, 0.0030310889132455347, -0.8660254037844385, 0.5000000000000001, -0.0020207259421636896, 0.002020725942163691], "XEkQbvcAPwxL.pattern.0.1.0" : [-0.0011741683082227008, 0.0033635454955010763, -0.8660254037844388, -0.4999999999999996, -0.0013558127776526088, 0.0026856391066747707], "XEkQbvcAPwxL.pattern.0.2.0" : [-0.0034999999999999996, 6.649131645110829E-4, -4.440892098500627E-16, -1.0, -0.001355812777652609, 0.0026856391066747715], "XEkQbvcAPwxL.pattern.0.3.0" : [-0.0017500000000000013, -0.0030310889132455347, 0.8660254037844386, -0.5000000000000001, -0.002020725942163691, 0.0020207259421636914], "XEkQbvcAPwxL.pattern.0.4.0" : [0.0011741683082226993, -0.0033635454955010763, 0.8660254037844388, 0.49999999999999944, -0.001355812777652609, 0.002685639106674772], "XEkQbvcAPwxL.pattern.0.5.0" : [0.0035000000000000005, -6.649131645110818E-4, 0.0, 1.0, -0.0013558127776526086, 0.002685639106674772], "XEkQbvcAPwxL.midPoint" : [0.0017500000000000005, 0.0030310889132455355], "XEkQbvcAPwxL.tangent" : [0.8560606750679328] };
                    {
                    }
                    var kVzuArcmMuuYYt_query;
                    kVzuArcmMuuYYt_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "FahXcprDRGHGTxC_2", { "sketchPlane" : qUnion([kVzuArcmMuuYYt_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                    skCircle(sketch, "XEkQbvcAPwxL.cCircle", { "construction" : true, "index" : "1" });
                    skLineSegment(sketch, "XEkQbvcAPwxL.seed", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "XEkQbvcAPwxL.pattern.0.1.0", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "XEkQbvcAPwxL.pattern.0.2.0", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "XEkQbvcAPwxL.pattern.0.3.0", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "XEkQbvcAPwxL.pattern.0.4.0", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "XEkQbvcAPwxL.pattern.0.5.0", { "construction" : false, "index" : "6" });
                    skPoint(sketch, "XEkQbvcAPwxL.midPoint", { "construction" : true, "index" : "1" });
                    {
                        var LHeHtxFkDQxKPa_query;
                        LHeHtxFkDQxKPa_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "XEkQbvcAPwxL.cCircle.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "XEkQbvcAPwxL.cCircle.center", "externalSecond" : qUnion([LHeHtxFkDQxKPa_query]) });
                    }
                    {
                        skConstraint(sketch, "XEkQbvcAPwxL.pattern.pattern", { "constraintType" : ConstraintType.CIRCULAR_PATTERN, "index" : "1", "name" : "", "patterng" : { 'value' : try(roundWithinTolerance(3)), 'expression' : "" }.value, "patternc1" : { 'value' : try(roundWithinTolerance(6)), 'expression' : "" }.value, "previouspatternc1" : { 'value' : try(roundWithinTolerance(6)), 'expression' : "" }.value, "maximumpatterng" : { 'value' : try(roundWithinTolerance(3)), 'expression' : "" }.value, "openPattern" : false, "localInstance0,0" : "XEkQbvcAPwxL.seed", "localInstance1,0" : "XEkQbvcAPwxL.seed.start", "localInstance2,0" : "XEkQbvcAPwxL.seed.end", "localInstance0,1" : "XEkQbvcAPwxL.pattern.0.1.0", "localInstance1,1" : "XEkQbvcAPwxL.pattern.0.1.0.start", "localInstance2,1" : "XEkQbvcAPwxL.pattern.0.1.0.end", "localInstance0,2" : "XEkQbvcAPwxL.pattern.0.2.0", "localInstance1,2" : "XEkQbvcAPwxL.pattern.0.2.0.start", "localInstance2,2" : "XEkQbvcAPwxL.pattern.0.2.0.end", "localInstance0,3" : "XEkQbvcAPwxL.pattern.0.3.0", "localInstance1,3" : "XEkQbvcAPwxL.pattern.0.3.0.start", "localInstance2,3" : "XEkQbvcAPwxL.pattern.0.3.0.end", "localInstance0,4" : "XEkQbvcAPwxL.pattern.0.4.0", "localInstance1,4" : "XEkQbvcAPwxL.pattern.0.4.0.start", "localInstance2,4" : "XEkQbvcAPwxL.pattern.0.4.0.end", "localInstance0,5" : "XEkQbvcAPwxL.pattern.0.5.0", "localInstance1,5" : "XEkQbvcAPwxL.pattern.0.5.0.start", "localInstance2,5" : "XEkQbvcAPwxL.pattern.0.5.0.end", "localPivot" : "XEkQbvcAPwxL.cCircle.center", "labelDistance" : 0.025589858714636537 * meter, "labelAngle" : 0.8560606750679329 * radian });
                    }
                    {
                        skConstraint(sketch, "XEkQbvcAPwxL.tangent", { "constraintType" : ConstraintType.TANGENT, "index" : "1", "name" : "", "localFirst" : "XEkQbvcAPwxL.cCircle", "localSecond" : "XEkQbvcAPwxL.seed" });
                    }
                    {
                        skConstraint(sketch, "XEkQbvcAPwxL.midPointConstraint", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "XEkQbvcAPwxL.midPoint", "localEntity2" : "XEkQbvcAPwxL.seed" });
                    }
                    {
                        skConstraint(sketch, "XEkQbvcAPwxL.snap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "XEkQbvcAPwxL.pattern.0.1.0.start", "localSecond" : "XEkQbvcAPwxL.seed.end" });
                    }
                    {
                        skConstraint(sketch, "XEkQbvcAPwxL.snap2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "XEkQbvcAPwxL.pattern.0.2.0.start", "localSecond" : "XEkQbvcAPwxL.pattern.0.1.0.end" });
                    }
                    {
                        skConstraint(sketch, "oGEQDVHejG5y", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "XEkQbvcAPwxL.pattern.0.3.0", "localSecond" : "XEkQbvcAPwxL.seed", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.6240847914221809, "labelDistance" : -0.05659856964678008 * meter });
                    }
                    {
                        skConstraint(sketch, "2aQzQYySlQen", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "XEkQbvcAPwxL.pattern.0.5.0" });
                    }
                    skSetInitialGuess(sketch, initialGuessFahXcprDRGHGTxC_2);
                    skSolve(sketch);
                }
            };
        try(features.FahXcprDRGHGTxC_2(id));
        features.FWg2tAdHidlsS3W_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xjeKwvgVcXXYAB_query;
                    xjeKwvgVcXXYAB_query = qSketchRegion(id + "FahXcprDRGHGTxC_2", true);
                    var dXWjkgWOBloVdu_query;
                    dXWjkgWOBloVdu_query=qCompressed(1.0,"&f51$eJytVltzqjoU/jM5L2dGh0AI8IgKLdsLGqitvjhcQotVoIht9defBWq1VrRzZs+IQdeXdc1a+f5pyWi05vmmTx0fhTyP33lo5umyLfRlB4sojFfe0o+f114Rp0nHKzwd98WfEneTcQdLyGbWnTXQe7OOMTQGHWPQnjgaSvP4OU68xUrHlWIP8aSIi025q+Uh4+uHQ5DRuTPAl5d4VaT57k8VtZmhu5Y9AEGa8bwyaYUtEVmhjh2MmxSZbXtceK+aR9R54kkz/BHn3M7A+lsZYKUoRE7XcNv3M2PgWu7E4Wj1yovgZeeAFToBcvWlKbTHQ33y9MTktgIetezOhClMZVo72FnTkKlkdLxsdx9M101W2gynmfFZ5OuQswDCcx6NoTurNuIyYUyEIFx7aPfsuwm8VuHHfKVTyAdlmGFpb8zU20ZpzFFQvHIKLy9cpjFMQS2kQR/OSkC1SYBvpfqmByNMYkTH5V8ykxn97rTSxE25CS8Njkz+2aZSlI7GeEJa85mwL/2/S54/c/ON2+TPH2fzsrwffaYzzAIWMu4EkObH9Olj7rAALyTZT4tid1SO1pgo7NENkTQlVKTZNQBBCx4V1xAygsPzUgsJmmU5dCOJV3Tqyq8LWYjixYIXeh7U72mIHJ4Iea3PiaBNNaiMeRvdEwN3bPYt0/bmt9GTx3xrjdeavJzwCxVpYIDhCKACPPhQGCkMe0ouGskoX0/jk9Q3RMjENiyM6ag7SPLumQOSeMiZpAFWQdfl2g25Xys/BpgJzsO0/Rw+bul5eS6g0/viwW956+G8c35kLqAd9U8ivN4LL9ve9ja6ICFmUeFZb5sSif2qgzhKo2jFi3KemV7Aq+FDHSycDjojfIY2FHc9I+jQRPDhVTNSNDaYazxdKVpDFJvQqMssj5MCWlRD1sA1mGO03W8KA/CKaPsAiA8BkOAIIEwSbgBE7yqAVj5fBdwwod5yUr3mQxnksUKlCOaX1R8ySMcBQc4QTP7aTOtFar3IqxcF9SJeK6oydFEE8UtQpNMUXz4OktJsEA19Tx1sJd+ST5UzAFQnuAEg4lWA+t27i4DrJrxbTnrXfCiDPCavEh3zSutFar3IqxcF9SJeKyJCvUj8KYJLmRyHSf3QBubRb3kDcp+sBmT9qIxKLtBLo+KECFSXeq0GBZnDqMijx0ibRh9xz56Jaea88MUCVPjINk3H2OvY3fNCNcnKhGNy4hwFTXbFtLIUxpGdwXYZdR76/QnwDyBnxhPMpu/k7DgtAxQnq8JLAj7wlsDlED71GLwFGpcNvaLgeQKKCWrbw8lJfgAuHskGbJFDZL7P2eglja1YcNW4C3FVA9nly6yVhhvIsyafcRnlbD6Xg3tPG79YDgZC5OkUDqUcdnC58E6jWiOmhbBS8MQvV2m/ElhPfD109ylvYp5yROCgZF1qefviEE6CJvyIlGmk8v+CQL0UWEmw/QVPwl1c+5Cgs34SuN+zhW64Hb+1ZNL13c8H48gWkKlN5oMh2zzw6eroIaEHs5VRohx+Mh/fMNig8mG0Vb3hk1/0BvBkUfigweLTzwjjvV7ZG4y/p4t34MlMFW/paFANeKuG/DRdcC9J4dhUL7vMQ4VoqUY5i+b3+aObxcdzLDrdV8pW6eyLxCFmFXzRczJGPXYzM9FpZk4LyYLfZKmBYYZ8PIWZpL7P+YNI5KTyRBVvWVYksA40iIa7K+ebdbEs6q8cUOG44Ht7yt21+q5sg6IcQGbFoqsh1urBtNgPoL/SCnDgAuGsnUWmApifdimQunKCOcOe5f4Fy6X2/6flfNI2qND0q7QX1Sg7nEku/Ae1B1Pf",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FWg2tAdHidlsS3W_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([xjeKwvgVcXXYAB_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(12 * millimeter), 'expression' : "12 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([dXWjkgWOBloVdu_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FWg2tAdHidlsS3W_2(id));
        features.FxjvUNGTdw1eNcg_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RAxIlkNZKOJUIg_query;
                    RAxIlkNZKOJUIg_query=qCompressed(1.0,"&278$eJyNkc1u4yAUhV/mzjJRcfxTLwnGiTWNk4KlNisLG5SgpsbFpE3evjiuuhlpFLEB7nfOvRz+LCN4Pit73US8Aams/lQyt+adPGxijgKQehDvjT6chdOmy4QTGG2CfyvVtVccLWDLilVR4qc6oztaZrQke56CsfqgO3EacOyNIy5AdU6766haCqC/Bx4CzVbUz3LUgzN2unwEwiiuim3pC6ZX9taykMsACokRR2geQy6Or21vM7Zar6oLqYMvbdW2990/xgfejCTwv7Qi65qWVVHtuYLhTbn2OA1QSN7OQ3ilb8/NZ4t3X5enQSk5TswiFrOEPbKUNaxlkik+Q4t5Mkd+zVACvXBO2e4B/YeeoXhkfxTB3eTibjK8m/QUSXzaOSZ0hHkCeuBOWJezlLRTqCnkL4fAYbnW8jTwxUsdmJ5enD1LxdrxW/CuvjlEDKmp5007C0KfTQqNMSclOtMvp40XhUC2u/032rPAKQ==",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FxjvUNGTdw1eNcg_2", { "entities" : qUnion([RAxIlkNZKOJUIg_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FxjvUNGTdw1eNcg_2(id));
        features.FqeThFb5wD0I35Q_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yGxKKEyawlvtEY_query;
                    yGxKKEyawlvtEY_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FCOVtak9a48jna3_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$TAmF0CVPAYXXR4C6S4$FACER6R7S7$isStartTR8CbA1S11.9$F7p6VmCKUFTTns9_1opExtrudeRbS8$CAP_FACE",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "FqeThFb5wD0I35Q_2", { "entities" : qUnion([yGxKKEyawlvtEY_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FqeThFb5wD0I35Q_2(id));
        features.FDueJyZO3idU2q5_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ZlbLaiOCUTGzbK_query;
                    ZlbLaiOCUTGzbK_query=qCompressed(1.0,"&607$eJylVF1zmzoQ/TO6L3fGjMVneAQMCY1tbKE64b4wAuQY1yACchP313fBuE6b3Gln+qCRkNhzds9+/OMaaH3k7WlhxhnKDrwueBG0onKwN4U7rKKi7FiVlU9HJktRz5hkDl6o71/oqeEx1lBEwttw6czTmb/ylzN/6SWxjURbPpU1O3QDsBEzxGtZylNv5TLk//iIdeTPbn3wZld2UrTnyxvkEd+hYbSEB9HwdqAMC1dFYeHgGGPFRIEXbST7YjP9Zl8zLcUvZcujBtif+xAHoALF9z717lJ/SUOaxBx1X7jMd2cHwiLOEXWqYOptVk7y+EgMYhKL3MQWKrtYslZSYnv5mdFGgdWYm8q7/xxQWnd2ikXjv8r2WHCS9z47q3QMZpQ2rKUYpc1Qwdvy61nuXhOCCdaI4VkgQeB4fs9LbIJNwGIofvBXNB3ucZ8AogIBjVbRPLpN4DjIWfLOUXv0EYvgfEDBOr0gnb3qcc7/ZbBZ4xbj6VunApbzMV8XToK3RJ065sBinM2Mi0hXZSwFK4YChwlHAX/1TG0r1huc6O4+nY4M/1a8feLBM4/0T5/i0666W7+KFJOcFITHOeTzQTy+7GOS44NmZEJKUf3CNFGBQVVhabB0WIYCiaqatqwlxGqhcLEi4ZLO8P84TFRjJJyolqIhKZq3jzY8qmw2+TNzHR34Vr63J9rv7XOlryfmviZT+z8b0hpMt+XhwKXT5h8gqvkfIE40kEbT0FzN6SZYhEHE9n+LlTy038LN0TaqhH+IdS266+2leDSiE936pSw/zOS5nxcuW+p3dbfUjw/Wuu+uuQCBAROPmDgb6lMf28aNZsmb+jChGqJh8DQCKiJqoCYMNPu8WCTQPjCr/Efqk59n1Q/vYBKUdSdZnfMlq2C0IfyTsxrkSzQrJiVvawDWkRetrubEMIlhXVuCKxMd+vrrnqx3ogzLKb0p71NVbLcdl5RXjSuKE4RmsDcKnul0S8mATA4/iQNntbgchoDi1Tyk75sQxtMzp7sgM15m01Az1sDWeDtWbXk7jBR3DjEPA+o7DinNCQ==",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "FDueJyZO3idU2q5_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([ZlbLaiOCUTGzbK_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "nonCircularRadius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FDueJyZO3idU2q5_2(id));
        features.FaDZdDi0mVoMJcG_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SeIGKeCKIItWGw_query;
                    SeIGKeCKIItWGw_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Plane 1" }
                    cPlane(context, id + "FaDZdDi0mVoMJcG_2", { "entities" : qUnion([SeIGKeCKIItWGw_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(18 * millimeter), 'expression' : "18 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FaDZdDi0mVoMJcG_2(id));
        features.F5xAwiBP9MkXqiV_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var eakFSpVnwLzCCZ_query;
                    eakFSpVnwLzCCZ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FaDZdDi0mVoMJcG_2planeOpS9$queryTypeS5$DUMMY",id);
                    var sxgcNaeHCKluYE_query;
                    sxgcNaeHCKluYE_query=qCompressed(1.0,"&2fd$eJx1kV2TmjAYhf9MetMZGBIB5ZKPuGVcQBO2Xa+YSKLGFUIh6vrvG1nbtdPpTSbkJOd9zuFL5IHVSfTXzKMbwEUvz4LPe9XETuYTx6zTcfUpdB5lzHdiCKFRvFH3KAOi1VJfy2snIgbwnw/qApw8YWO/l4NW/cfhDMQEh2Va5EZQneiZlqpNeYRAykNIIbSnNrQ922x8MBfvsT/ZqtV3uHajQ+XcUb42ot+JuX89XnYS0cWbTwZVORfZi6KjAfh5izbO44AucBl/q3BepuWaCjC8CV3vPzhTTmtAUi2Oz7QjPiMEkQlxiUf8ODA0FrOtjW3VtsVtS9hTIJuul60mAZ2CNFuSNC8pRIDLgTUbuTuNaRKmWQgz9K8yIsEJKEj6lObhc5XgJc4TnMdrQ616uZMtO5qCCScodk2F8zDG/wEyDQVgfnnl3WR2PogX5Hpt5agOv+v+xIVhZID+wMuyGk3g5MZEnPHvuXf7qEjWD/a+iViMFJ0yMYvOmHggecmyNYHujRy/lpj8TW46g+xmYrqU7aBZW4ucNSYogA/YtaFV3ZJpLfrW+LogLpafjwmaERTc75towraQiXc+kNVeyVQ65UwuKqS220HoUjRdpPiVBATVnxb3Yai2N2aYHi+po2Ct+r0ZH/wC+Bnvhw==",id);
                    annotation { "Feature Name" : "Draft 1" }
                    draft(context, id + "F5xAwiBP9MkXqiV_2", { "draftFeatureType" : DraftFeatureType.NEUTRAL_PLANE, "neutralPlane" : qUnion([eakFSpVnwLzCCZ_query]), "draftFaces" : qUnion([sxgcNaeHCKluYE_query]), "pullDirectionEntity" : qUnion([]), "partingEdges" : qUnion([]), "hintFaces" : qUnion([]), "partingLineSides" : PartingLineSides.ONE_SIDED, "alongPull" : true, "angle" : { 'value' : try(2 * degree), 'expression' : "2 deg" }.value, "pullDirection" : false, "secondAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondPullDirection" : true, "tangentPropagation" : true, "referenceEdgePropagation" : true, "reFillet" : false, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.F5xAwiBP9MkXqiV_2(id));
        features.Fhi8YSABurKkDiq_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var MKSIfBeBDMaNON_query;
                    MKSIfBeBDMaNON_query=qCompressed(1.0,"&92a$eJyNVltzokwQ/TPzvXxVWgxXeQSEDZsoOhAvebEQhogRhoUxifvrtxk16u6q+4Clds85py/TzX+2hsZbWu8GerhEKa3zd5p6NSss2ZEGWohllOZNXCzz123Mc1b2Yx5beCD/aYl2FQ2xggLif/OH1tOi747cYd8dOvPQRKzOX/My3jQWFsAxoiXP+a49ZcfI/foRqsjtf3NBzSpvOKv3f/aQQ1wr8oMhGFhFa0Hpp7aM/NTCIcZdHXlOMOHxmxmrvXUZKwv8kdc0qID9RxuiAEpR+OhGzsPCHUZ+NA8pat4oT1Z7AX4aJiiyCk9yJiNrPpsRzTFAkWc5LjFIj5hOsmczkWdU+qRwHp+9KCobc4FZ5X7yeptSkkB44dQdRYv2IMSrEwk+DfHZJnq5oWV6SDQWdtwmlchEIarVazNENKJfUhpd3NW68KVDkUc/HV3J2HiC56q9XkiH0v1f0PqVej9ooH7/Hu5WxcP4ky0wSUhKaJhAkqZs9rEOSYI3irZknLPiko3g5cG7I0tdBXFW3XJQ0YZm/JaHhqD0q6suSbdNpuWWeaO/RNrbRpOyfLOh3KqT62c6cgzPEsX251wyX8xgFHj3vZ/kJJp4A98L4vV97/m0/ulPtqZWzOnRE/qFZVlDeVs6N32lolhGiKXzy9MaGksRFJIlE5wS2RStpKOJSyJ3dlbZDgY6vIQHqHEKD+0aKC+qOi85tJKJ/GHkktB1ogtAAzQp8kG+ooJ8Rds7tOZTZK0pNJA/GBEAumg05QDUijvEB8xNyOOaR1fk7W/awI6H6kPZDNXt1Bi3vf/EslYtXFRrtGhvsGh4RQISRf8SLuM92RXhJyFfJvMvivG5o5KBVKK2Pa7KZ6S9E6lyM1vCdp9UOXf8O+mpPhmRl1cZDw7ajQJm9yUJBMFyMw+adpH866rOsW6R4n8hNS6SfyNSWfsnUuXc8QqpCh7ZERbfhd130f1Y1JToxhFWuQ8rpF5rleuXykDeKON1Ns3Ml+wjfwoWMqvCFd1s4FYtUeB5oRuJi0VAeDuQsHpjigBiD3n2UH/M35/17fTnlI9bRE/MVrGh7CdYz2JDHUKQxC5SDzvPDvrzMwIdFAZiiVcMBlNQAYaG+s+DwZzI7d53ZzClLvf+l0jYqnnZ8LhM6DAu4DUB4QvdCawAVo1izmldArCKnGB0Ok56KenR0yak3Y6aIe99TcYrlvu5FPXyR4hOTOaIFpXN0h3k28TH4oDUgPRhimrwJgKTui/9tl87mtxdggouTrMNjUt2/CL69ReG3qOP",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "Fhi8YSABurKkDiq_2", { "entities" : qUnion([MKSIfBeBDMaNON_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.Fhi8YSABurKkDiq_2(id));
        return context;
    }, millimeter, {});
