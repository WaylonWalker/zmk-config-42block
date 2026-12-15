FeatureScript 3149;
import(path : "onshape/std/geometry.fs", version : "3149.0");

annotation { "Default Units" : ["cubicMillimeter", "degree", "degreePerSecond", "footPoundForce", "hertz", "inchPound", "millimeter", "millimeterPerSecondSquared", "pound", "poundForce", "poundPerCubicInch", "poundPerSquareInch", "second", "squareMillimeter"] }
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
        features.FxNMkv8TGP8vEZj_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFxNMkv8TGP8vEZj_0 = { "6F1DqHPtcgIU.bottom" : [-0.007853277075290672, 0.01750000000000003, 1.0, 0.0, -9.467229247093131E-4, 0.001653277075290685], "6F1DqHPtcgIU.top" : [-0.03211882036995312, -0.017499999999999995, 1.0, 0.0, 0.023318820369953128, 0.025918820369953133], "6F1DqHPtcgIU.left" : [-0.008799999999999985, 0.015434427112340953, -1.8369701987210297E-16, -1.0, -0.0020655728876590763, 0.03293442711234093], "6F1DqHPtcgIU.right" : [-0.006199999999999976, 0.07355737879872326, -1.8369701987210297E-16, -1.0, 0.05605737879872323, 0.09105737879872325], "t5CkKM1UjRaY.bottom" : [0.058761480682343256, 0.01750000000000003, 1.0, 0.0, -0.052561480682343245, -0.04996148068234324], "t5CkKM1UjRaY.top" : [0.03449593738768081, -0.017499999999999995, 1.0, 0.0, -0.028295937387680804, -0.025695937387680806], "t5CkKM1UjRaY.left" : [0.006200000000000011, 1.316594626162804E-4, -1.8369701987210297E-16, -1.0, -0.017368340537383748, 0.01763165946261626], "t5CkKM1UjRaY.right" : [0.008800000000000016, 0.028803281560540215, -1.8369701987210297E-16, -1.0, 0.011303281560540186, 0.04630328156054019], "Mxgqx5791wxu" : [-0.016784717898888572, 0.03337870036710803, 0.44925449582888505, -0.8934038269324429, 0.01777326208868894, 0.056949275157912815] };
                    {
                    }
                    var secKvbeFNNearB_query;
                    secKvbeFNNearB_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FxNMkv8TGP8vEZj_0", { "sketchPlane" : qUnion([secKvbeFNNearB_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "6F1DqHPtcgIU.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "6F1DqHPtcgIU.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "6F1DqHPtcgIU.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "6F1DqHPtcgIU.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "t5CkKM1UjRaY.bottom", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "t5CkKM1UjRaY.top", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "t5CkKM1UjRaY.left", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "t5CkKM1UjRaY.right", { "construction" : false, "index" : "8" });
                    skLineSegment(sketch, "Mxgqx5791wxu", { "construction" : true, "index" : "9" });
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "6F1DqHPtcgIU.top", "localSecond" : "6F1DqHPtcgIU.left" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "6F1DqHPtcgIU.bottom", "localSecond" : "6F1DqHPtcgIU.top" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "6F1DqHPtcgIU.left", "localSecond" : "6F1DqHPtcgIU.right" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "6F1DqHPtcgIU.top" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "6F1DqHPtcgIU.bottom.start", "localSecond" : "6F1DqHPtcgIU.left.start" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "6F1DqHPtcgIU.bottom.end", "localSecond" : "6F1DqHPtcgIU.right.start" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "6F1DqHPtcgIU.top.start", "localSecond" : "6F1DqHPtcgIU.left.end" });
                    }
                    {
                        skConstraint(sketch, "6F1DqHPtcgIU.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "6F1DqHPtcgIU.top.end", "localSecond" : "6F1DqHPtcgIU.right.end" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "t5CkKM1UjRaY.top", "localSecond" : "t5CkKM1UjRaY.left" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "3", "name" : "", "localFirst" : "t5CkKM1UjRaY.bottom", "localSecond" : "t5CkKM1UjRaY.top" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "4", "name" : "", "localFirst" : "t5CkKM1UjRaY.left", "localSecond" : "t5CkKM1UjRaY.right" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "t5CkKM1UjRaY.top" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "t5CkKM1UjRaY.bottom.start", "localSecond" : "t5CkKM1UjRaY.left.start" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "t5CkKM1UjRaY.bottom.end", "localSecond" : "t5CkKM1UjRaY.right.start" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "t5CkKM1UjRaY.top.start", "localSecond" : "t5CkKM1UjRaY.left.end" });
                    }
                    {
                        skConstraint(sketch, "t5CkKM1UjRaY.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "t5CkKM1UjRaY.top.end", "localSecond" : "t5CkKM1UjRaY.right.end" });
                    }
                    {
                        skConstraint(sketch, "SGn0Uu0QlYv3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "t5CkKM1UjRaY.bottom", "localSecond" : "6F1DqHPtcgIU.bottom" });
                    }
                    {
                        skConstraint(sketch, "SovRvtt7e0iX", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "6F1DqHPtcgIU.top", "localSecond" : "t5CkKM1UjRaY.top" });
                    }
                    {
                        skConstraint(sketch, "389rkusMtSZq", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "t5CkKM1UjRaY.top", "localSecond" : "6F1DqHPtcgIU.top" });
                    }
                    {
                        skConstraint(sketch, "Mxgqx5791wxu.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "Mxgqx5791wxu.start", "localSecond" : "6F1DqHPtcgIU.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "Mxgqx5791wxu.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "Mxgqx5791wxu.end", "localSecond" : "t5CkKM1UjRaY.top.end" });
                    }
                    {
                        var TsKMYKKetvqQOE_query;
                        TsKMYKKetvqQOE_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "cEC5seaA3ElX", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "externalEntity1" : qUnion([TsKMYKKetvqQOE_query]), "localEntity2" : "Mxgqx5791wxu" });
                    }
                    {
                        skConstraint(sketch, "JqcmhZxWbkmL", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "t5CkKM1UjRaY.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2.6 * millimeter), 'expression' : "2.6 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5422653876884396, "labelDistance" : 0.006844772278830832 * meter });
                    }
                    {
                        skConstraint(sketch, "UhP8sV37pneS", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "t5CkKM1UjRaY.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(35 * millimeter), 'expression' : "35 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.8709432181206819, "labelDistance" : -0.03134422914009712 * meter });
                    }
                    {
                        skConstraint(sketch, "COvuXClDu0xs", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "6F1DqHPtcgIU.right", "localSecond" : "t5CkKM1UjRaY.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(12.4 * millimeter), 'expression' : "12.4 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.7042574922161676, "labelDistance" : 0.033565573394298547 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFxNMkv8TGP8vEZj_0);
                    skSolve(sketch);
                }
            };
        try(features.FxNMkv8TGP8vEZj_0(id));
        features.F7uDK6L4laPfNyg_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF7uDK6L4laPfNyg_0 = { "FMUwl2gnhS9s.bottom" : [3.1228493378257503E-18, 0.017, 1.0, 0.0, -0.009000000000000001, 0.009000000000000005], "FMUwl2gnhS9s.top" : [1.349783804395672E-34, -0.017, 1.0, 0.0, -0.009000000000000005, 0.009000000000000001], "FMUwl2gnhS9s.left" : [-0.009000000000000001, -0.0023124325164804, -1.8369701987210297E-16, -1.0, -0.019312432516480404, 0.014687567483519601], "FMUwl2gnhS9s.right" : [0.009000000000000005, -0.0023124325164804033, -1.8369701987210297E-16, -1.0, -0.019312432516480404, 0.014687567483519598], "FMUwl2gnhS9s.middle" : [0.0, 0.0] };
                    {
                    }
                    var wUloAVENMMvkxU_query;
                    wUloAVENMMvkxU_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "F7uDK6L4laPfNyg_0", { "sketchPlane" : qUnion([wUloAVENMMvkxU_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "FMUwl2gnhS9s.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "FMUwl2gnhS9s.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "FMUwl2gnhS9s.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "FMUwl2gnhS9s.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "FMUwl2gnhS9s.middle", { "construction" : true, "index" : "1" });
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "FMUwl2gnhS9s.middle", "localEntity1" : "FMUwl2gnhS9s.top.start", "localEntity2" : "FMUwl2gnhS9s.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "FMUwl2gnhS9s.middle", "localEntity1" : "FMUwl2gnhS9s.top.end", "localEntity2" : "FMUwl2gnhS9s.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "FMUwl2gnhS9s.top", "localSecond" : "FMUwl2gnhS9s.left" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "FMUwl2gnhS9s.bottom", "localSecond" : "FMUwl2gnhS9s.top" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "FMUwl2gnhS9s.left", "localSecond" : "FMUwl2gnhS9s.right" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "FMUwl2gnhS9s.top" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "FMUwl2gnhS9s.bottom.start", "localSecond" : "FMUwl2gnhS9s.left.start" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "FMUwl2gnhS9s.bottom.end", "localSecond" : "FMUwl2gnhS9s.right.start" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "FMUwl2gnhS9s.top.start", "localSecond" : "FMUwl2gnhS9s.left.end" });
                    }
                    {
                        skConstraint(sketch, "FMUwl2gnhS9s.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "FMUwl2gnhS9s.top.end", "localSecond" : "FMUwl2gnhS9s.right.end" });
                    }
                    {
                        var XFmdoNWRjvzEeg_query;
                        XFmdoNWRjvzEeg_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "FMUwl2gnhS9s.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "FMUwl2gnhS9s.middle", "externalSecond" : qUnion([XFmdoNWRjvzEeg_query]) });
                    }
                    {
                        skConstraint(sketch, "ynhXDN2frzAZ", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "FMUwl2gnhS9s.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(18 * millimeter), 'expression' : "18 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.373360305635187, "labelDistance" : -0.006046041447869979 * meter });
                    }
                    {
                        skConstraint(sketch, "C9iqLEjcf0Dm", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "FMUwl2gnhS9s.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(34 * millimeter), 'expression' : "34 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5472698978782369, "labelDistance" : -0.02160984510111119 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessF7uDK6L4laPfNyg_0);
                    skSolve(sketch);
                }
            };
        try(features.F7uDK6L4laPfNyg_0(id));
        features.FkP2n2FwtVWpJfT_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFkP2n2FwtVWpJfT_0 = { "6NddMnB1nTS9.bottom" : [-7.96593843928091E-4, 0.029, 1.0, 0.0, -0.016203406156071905, 0.01779659384392809], "6NddMnB1nTS9.top" : [-7.965938439280906E-4, -0.018299999999999993, 1.0, 0.0, -0.01620340615607191, 0.017796593843928094], "6NddMnB1nTS9.left" : [-0.017, -0.014730400971107522, 6.123233995736766E-17, -1.0, -0.04373040097110753, 0.0035695990288924714], "6NddMnB1nTS9.right" : [0.017, -0.014730400971107522, 6.123233995736766E-17, -1.0, -0.04373040097110753, 0.0035695990288924714], "8Rz2fb0EkzUM" : [0.0, 0.0115, 0.0, 1.0, -0.011500000000000003, 0.0175] };
                    {
                    }
                    var ugAtSeIdLWiWus_query;
                    ugAtSeIdLWiWus_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "FkP2n2FwtVWpJfT_0", { "sketchPlane" : qUnion([ugAtSeIdLWiWus_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "6NddMnB1nTS9.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "6NddMnB1nTS9.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "6NddMnB1nTS9.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "6NddMnB1nTS9.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "8Rz2fb0EkzUM", { "construction" : true, "index" : "5" });
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "6NddMnB1nTS9.top", "localSecond" : "6NddMnB1nTS9.left" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "6NddMnB1nTS9.bottom", "localSecond" : "6NddMnB1nTS9.top" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "6NddMnB1nTS9.left", "localSecond" : "6NddMnB1nTS9.right" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "6NddMnB1nTS9.top" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "6NddMnB1nTS9.bottom.start", "localSecond" : "6NddMnB1nTS9.left.start" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "6NddMnB1nTS9.bottom.end", "localSecond" : "6NddMnB1nTS9.right.start" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "6NddMnB1nTS9.top.start", "localSecond" : "6NddMnB1nTS9.left.end" });
                    }
                    {
                        skConstraint(sketch, "6NddMnB1nTS9.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "6NddMnB1nTS9.top.end", "localSecond" : "6NddMnB1nTS9.right.end" });
                    }
                    {
                        var AXYoQNPEcPPNZp_query;
                        AXYoQNPEcPPNZp_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$t5CkKM1UjRaYtop",id);
                        skConstraint(sketch, "RoXjSMmHSAdf", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([AXYoQNPEcPPNZp_query]), "localSecond" : "6NddMnB1nTS9.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.8 * millimeter), 'expression' : "0.8 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.2616547726398439, "labelDistance" : -0.013191678739420367 * meter });
                    }
                    {
                        var NzQtDBfeUYKXHH_query;
                        NzQtDBfeUYKXHH_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMUwl2gnhS9sbottom",id);
                        skConstraint(sketch, "cNRgyBnDvXOd", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "externalFirst" : qUnion([NzQtDBfeUYKXHH_query]), "localSecond" : "6NddMnB1nTS9.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(12 * millimeter), 'expression' : "12 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.23890549783476736, "labelDistance" : -0.018534620452877494 * meter });
                    }
                    {
                        var HuqXFdlAUfCkQM_query;
                        HuqXFdlAUfCkQM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "8Rz2fb0EkzUM.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "8Rz2fb0EkzUM.start", "externalSecond" : qUnion([HuqXFdlAUfCkQM_query]) });
                    }
                    {
                        skConstraint(sketch, "8Rz2fb0EkzUM.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "8Rz2fb0EkzUM.end", "localEntity2" : "6NddMnB1nTS9.bottom" });
                    }
                    {
                        skConstraint(sketch, "PgaHDzi1KNep", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "8Rz2fb0EkzUM" });
                    }
                    {
                        var sBBwZWBcnwTGRl_query;
                        sBBwZWBcnwTGRl_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$FMUwl2gnhS9sright",id);
                        skConstraint(sketch, "vgZS5Iby04H2", { "constraintType" : ConstraintType.DISTANCE, "index" : "3", "name" : "", "externalFirst" : qUnion([sBBwZWBcnwTGRl_query]), "localSecond" : "6NddMnB1nTS9.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 3.3303169482660206, "labelDistance" : 0.01028506079314011 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFkP2n2FwtVWpJfT_0);
                    skSolve(sketch);
                }
            };
        try(features.FkP2n2FwtVWpJfT_0(id));
        features.F963HRcLm3oc33H_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF963HRcLm3oc33H_1 = { "f4SYXnsohYdK.bottom" : [-0.004415803563736117, -0.018299999999999993, 1.0, 0.0, -0.0010841964362638817, 0.009915803563736116], "f4SYXnsohYdK.top" : [-0.004415803563736117, -0.016999999999999994, 1.0, 0.0, -0.0010841964362638817, 0.009915803563736116], "f4SYXnsohYdK.left" : [-0.005499999999999999, -0.017399999999999995, 6.123233995736766E-17, 1.0, -8.99999999999998E-4, 4.0000000000000105E-4], "f4SYXnsohYdK.right" : [0.0055000000000000005, -0.017399999999999995, 6.123233995736766E-17, 1.0, -8.99999999999998E-4, 4.0000000000000105E-4], "520DxAiTAiVO" : [0.0, -0.016999999999999994] };
                    {
                    }
                    var IypSHFKoIYFPtM_query;
                    IypSHFKoIYFPtM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "F963HRcLm3oc33H_1", { "sketchPlane" : qUnion([IypSHFKoIYFPtM_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "f4SYXnsohYdK.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "f4SYXnsohYdK.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "f4SYXnsohYdK.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "f4SYXnsohYdK.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "520DxAiTAiVO", { "construction" : false, "index" : "1" });
                    {
                        var pnUrJfesmEoNCR_query;
                        pnUrJfesmEoNCR_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9top",id);
                        skConstraint(sketch, "f4SYXnsohYdK.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "f4SYXnsohYdK.bottom.start", "externalSecond" : qUnion([pnUrJfesmEoNCR_query]) });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "f4SYXnsohYdK.top", "localSecond" : "f4SYXnsohYdK.left" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "f4SYXnsohYdK.bottom", "localSecond" : "f4SYXnsohYdK.top" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "f4SYXnsohYdK.left", "localSecond" : "f4SYXnsohYdK.right" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "f4SYXnsohYdK.top" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "f4SYXnsohYdK.bottom.start", "localSecond" : "f4SYXnsohYdK.left.start" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "f4SYXnsohYdK.bottom.end", "localSecond" : "f4SYXnsohYdK.right.start" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "f4SYXnsohYdK.top.start", "localSecond" : "f4SYXnsohYdK.left.end" });
                    }
                    {
                        skConstraint(sketch, "f4SYXnsohYdK.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "f4SYXnsohYdK.top.end", "localSecond" : "f4SYXnsohYdK.right.end" });
                    }
                    {
                        skConstraint(sketch, "ajIqJr7DP73G", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "f4SYXnsohYdK.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.3 * millimeter), 'expression' : "1.3 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -1.5766926461565614, "labelDistance" : 0.008802082622423768 * meter });
                    }
                    {
                        skConstraint(sketch, "GhhScgdXlD0y", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "f4SYXnsohYdK.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(11 * millimeter), 'expression' : "11 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3775841068402938, "labelDistance" : 0.006905348202586179 * meter });
                    }
                    {
                        skConstraint(sketch, "520DxAiTAiVO.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "520DxAiTAiVO", "localEntity2" : "f4SYXnsohYdK.top" });
                    }
                    {
                        var KLRtWLxmAiJQnN_query;
                        KLRtWLxmAiJQnN_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "FVx58W0UROXC", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "externalFirst" : qUnion([KLRtWLxmAiJQnN_query]), "localSecond" : "520DxAiTAiVO" });
                    }
                    skSetInitialGuess(sketch, initialGuessF963HRcLm3oc33H_1);
                    skSolve(sketch);
                }
            };
        try(features.F963HRcLm3oc33H_1(id));
        features.FaD1JJyNZ3MXGNT_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFaD1JJyNZ3MXGNT_1 = { "jWndxUOr8FJP" : [0.011, 0.023, 1.0, 0.0, 0.0022500000000000003, -1.0], "FP3DPZRoHrTg" : [2.4287864069012785E-18, 0.02, 8.0959546896709305E-16, -1.0, -0.009000000000000001, 0.002999999999999999], "1AvaJdM2ZrnX" : [0.002505266160487753, 0.023, 1.0, 0.0, -0.002505266160487753, 0.008494733839512245], "VUXj40duyXwf" : [-0.004339145990643609, 0.023, -1.0, -1.8369701987210302E-16, -0.004339145990643609, 0.006660854009356391], "ciPkQm1f5hCb" : [-0.011, 0.022999999999999996, 1.0, 0.0, 0.0022500000000000003, -1.0] };
                    {
                        features.F5iYGTLNPOaBnpB = function(id)
                            {
                                annotation { 'unused' : true }
                                var features = features;
                                if (true)
                                {
                                    {
                                    }
                                    var jNtOhdWMsMYpYA_query;
                                    jNtOhdWMsMYpYA_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottom",id);
                                    annotation { "Feature Name" : "Edge point" }
                                    cPoint(context, id + "F5iYGTLNPOaBnpB", { "entities" : qUnion([jNtOhdWMsMYpYA_query]), "parameter" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                                }
                            };
                        try(features.F5iYGTLNPOaBnpB(id));
                    }
                    var GgMZgsnJSAsGAx_query;
                    GgMZgsnJSAsGAx_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FaD1JJyNZ3MXGNT_1", { "sketchPlane" : qUnion([GgMZgsnJSAsGAx_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "jWndxUOr8FJP", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "FP3DPZRoHrTg", { "construction" : true, "index" : "1" });
                    skLineSegment(sketch, "1AvaJdM2ZrnX", { "construction" : true, "index" : "2" });
                    skLineSegment(sketch, "VUXj40duyXwf", { "construction" : true, "index" : "3" });
                    skCircle(sketch, "ciPkQm1f5hCb", { "construction" : false, "index" : "2" });
                    {
                        skConstraint(sketch, "O1r2rDfLJEqM", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "jWndxUOr8FJP", "length" : { 'value' : try(4.5 * millimeter), 'expression' : "4.5 mm" }.value, "labelRatio" : 5.447207631977457, "labelAngle" : 0.7737758512750157 * radian });
                    }
                    {
                        var wCyLTVQPlXUlLn_query;
                        wCyLTVQPlXUlLn_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$8Rz2fb0EkzUMend",id);
                        skConstraint(sketch, "FP3DPZRoHrTg.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "FP3DPZRoHrTg.start", "externalSecond" : qUnion([wCyLTVQPlXUlLn_query]) });
                    }
                    {
                        var mOMXXFFmrjJkBd_query;
                        mOMXXFFmrjJkBd_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$FMUwl2gnhS9sbottom",id);
                        skConstraint(sketch, "FP3DPZRoHrTg.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "FP3DPZRoHrTg.end", "externalEntity2" : qUnion([mOMXXFFmrjJkBd_query]) });
                    }
                    {
                        skConstraint(sketch, "1AvaJdM2ZrnX.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "1AvaJdM2ZrnX.end", "localSecond" : "jWndxUOr8FJP.center" });
                    }
                    {
                        skConstraint(sketch, "dVPbAkZZfd9Y", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "1AvaJdM2ZrnX" });
                    }
                    {
                        skConstraint(sketch, "9KwAXZby5Qu9", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "1AvaJdM2ZrnX", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(11 * millimeter), 'expression' : "11 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6055817644865765, "labelDistance" : -0.008435766115390144 * meter });
                    }
                    {
                        skConstraint(sketch, "VUXj40duyXwf.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "VUXj40duyXwf.start", "localSecond" : "1AvaJdM2ZrnX.start" });
                    }
                    {
                        skConstraint(sketch, "VUXj40duyXwf.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "VUXj40duyXwf", "localSecond" : "FP3DPZRoHrTg" });
                    }
                    {
                        skConstraint(sketch, "eKy2ucF90Mpr", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "VUXj40duyXwf", "localSecond" : "1AvaJdM2ZrnX" });
                    }
                    {
                        skConstraint(sketch, "ciPkQm1f5hCb.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "ciPkQm1f5hCb.center", "localSecond" : "VUXj40duyXwf.end" });
                    }
                    {
                        skConstraint(sketch, "4LXRgr4jOqsz", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "ciPkQm1f5hCb", "localSecond" : "jWndxUOr8FJP" });
                    }
                    {
                        var oqVeJJzCFgwIfR_query;
                        oqVeJJzCFgwIfR_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1Sf.7$F5iYGTLNPOaBnpBpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "OksxLbcPGsja", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([oqVeJJzCFgwIfR_query]), "localSecond" : "1AvaJdM2ZrnX.start", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "alignment" : DimensionAlignment.ANTI_ALIGNED, "labelRatio" : 0.5345161671630618, "labelDistance" : 0.022099293669657235 * meter });
                    }
                    {
                        skConstraint(sketch, "ErtUcsmQyRcg", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "1AvaJdM2ZrnX.start", "localSecond" : "FP3DPZRoHrTg" });
                    }
                    skSetInitialGuess(sketch, initialGuessFaD1JJyNZ3MXGNT_1);
                    skSolve(sketch);
                }
            };
        try(features.FaD1JJyNZ3MXGNT_1(id));
        features.FLuMBW4YtJ6bHbS_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFLuMBW4YtJ6bHbS_1 = { "SVmpon8By6A5" : [0.011, 0.02375, 1.0, 0.0, 0.00375, -1.0], "maWhVm5q5aJX" : [-0.011, 0.02375, 1.0, 0.0, 0.00375, -1.0] };
                    {
                    }
                    var cNeuYVeirBRuOe_query;
                    cNeuYVeirBRuOe_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FLuMBW4YtJ6bHbS_1", { "sketchPlane" : qUnion([cNeuYVeirBRuOe_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "SVmpon8By6A5", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "maWhVm5q5aJX", { "construction" : false, "index" : "2" });
                    {
                        var CMRAzyBzlxDlIY_query;
                        CMRAzyBzlxDlIY_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaD1JJyNZ3MXGNT_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$jWndxUOr8FJPcenter",id);
                        skConstraint(sketch, "SVmpon8By6A5.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "SVmpon8By6A5.center", "externalSecond" : qUnion([CMRAzyBzlxDlIY_query]) });
                    }
                    {
                        skConstraint(sketch, "A17THevZoIWx", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "SVmpon8By6A5", "length" : { 'value' : try(7.5 * millimeter), 'expression' : "7.5 mm" }.value, "labelRatio" : 2.1914706396773145, "labelAngle" : 0.6798788105171706 * radian });
                    }
                    {
                        var dYnnhWJTNXwOjJ_query;
                        dYnnhWJTNXwOjJ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaD1JJyNZ3MXGNT_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$VUXj40duyXwfend",id);
                        skConstraint(sketch, "maWhVm5q5aJX.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "maWhVm5q5aJX.center", "externalSecond" : qUnion([dYnnhWJTNXwOjJ_query]) });
                    }
                    {
                        skConstraint(sketch, "pftTCwkNkdhL", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "maWhVm5q5aJX", "localSecond" : "SVmpon8By6A5" });
                    }
                    skSetInitialGuess(sketch, initialGuessFLuMBW4YtJ6bHbS_1);
                    skSolve(sketch);
                }
            };
        try(features.FLuMBW4YtJ6bHbS_1(id));
        features.Fq6S5qk2iqWMKyx_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFq6S5qk2iqWMKyx_2 = { "qFGpv9q1QwOW" : [0.010000000000000004, 0.022000000000000002, 1.0, 0.0, 0.002875, -1.0], "a1OzxsjWs591" : [-0.009999999999999995, 0.021999999999999995, 1.0, 0.0, 0.002875, -1.0] };
                    {
                    }
                    var PZTOIdvoWHFQSM_query;
                    PZTOIdvoWHFQSM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 15" }
                    var sketch = newSketch(context, id + "Fq6S5qk2iqWMKyx_2", { "sketchPlane" : qUnion([PZTOIdvoWHFQSM_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "qFGpv9q1QwOW", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "a1OzxsjWs591", { "construction" : false, "index" : "2" });
                    {
                        var cVrzJnSzTbixcA_query;
                        cVrzJnSzTbixcA_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaD1JJyNZ3MXGNT_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$jWndxUOr8FJPcenter",id);
                        skConstraint(sketch, "qFGpv9q1QwOW.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "qFGpv9q1QwOW.center", "externalSecond" : qUnion([cVrzJnSzTbixcA_query]) });
                    }
                    {
                        skConstraint(sketch, "gs8R8eRJSj7z", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "qFGpv9q1QwOW", "length" : { 'value' : try(5.75 * millimeter), 'expression' : "5.75 mm" }.value, "labelRatio" : 8.09158655616963, "labelAngle" : -1.4226186781320966 * radian });
                    }
                    {
                        var LJEmTuEvooPvFl_query;
                        LJEmTuEvooPvFl_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FaD1JJyNZ3MXGNT_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$VUXj40duyXwfend",id);
                        skConstraint(sketch, "a1OzxsjWs591.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "a1OzxsjWs591.center", "externalSecond" : qUnion([LJEmTuEvooPvFl_query]) });
                    }
                    {
                        skConstraint(sketch, "vPaOxmmyAzpF", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "qFGpv9q1QwOW", "localSecond" : "a1OzxsjWs591" });
                    }
                    skSetInitialGuess(sketch, initialGuessFq6S5qk2iqWMKyx_2);
                    skSolve(sketch);
                }
            };
        try(features.Fq6S5qk2iqWMKyx_2(id));
        features.F5qDA46NENLVOU6_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF5qDA46NENLVOU6_0 = { "UmejJMnE4Y1l" : [-0.011, 0.023, 1.0, 0.0, 0.0022500000000000003, -1.0], "gv4sOiUu0kvh" : [0.011, 0.023, 1.0, 0.0, 0.0022500000000000003, -1.0] };
                    {
                    }
                    var xpOXxRLIujNThJ_query;
                    xpOXxRLIujNThJ_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS8$TOPOLOGYS8$entitiesA1A2C0M5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fq6S5qk2iqWMKyx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$a1OzxsjWs591R5R6R7R8R9CcA1S-d.7$imprintRcS7$IMPRINTD1R5C7S4$FACER7R8R9R12RcR13",id);
                    annotation { "Feature Name" : "Sketch 16" }
                    var sketch = newSketch(context, id + "F5qDA46NENLVOU6_0", { "sketchPlane" : qUnion([xpOXxRLIujNThJ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "UmejJMnE4Y1l", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "gv4sOiUu0kvh", { "construction" : false, "index" : "2" });
                    {
                        var IxXPyTJpaDHXCl_query;
                        IxXPyTJpaDHXCl_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fq6S5qk2iqWMKyx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$a1OzxsjWs591center",id);
                        skConstraint(sketch, "UmejJMnE4Y1l.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "UmejJMnE4Y1l.center", "externalSecond" : qUnion([IxXPyTJpaDHXCl_query]) });
                    }
                    {
                        var nydoeRcfoRCVXW_query;
                        nydoeRcfoRCVXW_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fq6S5qk2iqWMKyx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$qFGpv9q1QwOWcenter",id);
                        skConstraint(sketch, "gv4sOiUu0kvh.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "gv4sOiUu0kvh.center", "externalSecond" : qUnion([nydoeRcfoRCVXW_query]) });
                    }
                    {
                        skConstraint(sketch, "HMy8LWhSRcjM", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "gv4sOiUu0kvh", "localSecond" : "UmejJMnE4Y1l" });
                    }
                    {
                        skConstraint(sketch, "CIm01a9nJWfL", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "UmejJMnE4Y1l", "length" : { 'value' : try(4.5 * millimeter), 'expression' : "4.5 mm" }.value, "labelRatio" : 6.03251317326879, "labelAngle" : 0.6335638316344486 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessF5qDA46NENLVOU6_0);
                    skSolve(sketch);
                }
            };
        try(features.F5qDA46NENLVOU6_0(id));
        features.FRqOg3sDwSXjIEA_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var tbbRrSEXSquSEX_query;
                    tbbRrSEXSquSEX_query=qCompressed(1.0,"&217$eJyNkF1vgjAUhv/M2aXGIohe8unYBri22eKVAVq1cVBW6gz/fhUXs8VdeNO05+nznp4++A68HrnqU4cgC5joiroUu2OhhWzCQhceSq1bQvuWkznQfJW/5Mu12fJGCy1459meFUxMWgmMK/HFWaxkPVSKy6X+LPsFRNcDsSEKl5FR9qLTUvU/8QGOPJrkmQGy5WronDDfgoR5iCA0nkF8WFmNFZ/023v7tKWbyUkonrdkAZ/nqYYgBuQ5osHjJspoQteEQ3fgutpfHpAwUpmgWcZY2viooWRRSq1ljR08wy6e40VQmXYjNnZB1K0SjcYVcSFJVzjJaDhCl4mxPaxXC5e4wgxzMkLT8RS0bH8xZBmIpuE9rg0ffKtvZYyKO2wHlNjt/9WNErjm82MviP6ybyoBpj0=",id);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "FRqOg3sDwSXjIEA_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([tbbRrSEXSquSEX_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FRqOg3sDwSXjIEA_0(id));
        features.FV8HrMdwVs3bqy6_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YTBgvtWlyMaHRh_query;
                    YTBgvtWlyMaHRh_query = qSketchRegion(id + "F7uDK6L4laPfNyg_0", true);
                    var sjWlasqltvyvXU_query;
                    sjWlasqltvyvXU_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "FV8HrMdwVs3bqy6_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([YTBgvtWlyMaHRh_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([sjWlasqltvyvXU_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FV8HrMdwVs3bqy6_1(id));
        features.FumQQ5WxF9TzEul_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var LnVLCjORrgcRjK_query;
                    LnVLCjORrgcRjK_query = qSketchRegion(id + "FxNMkv8TGP8vEZj_0", true);
                    var TyUEoUvbCdYrmk_query;
                    TyUEoUvbCdYrmk_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "FumQQ5WxF9TzEul_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([LnVLCjORrgcRjK_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([TyUEoUvbCdYrmk_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FumQQ5WxF9TzEul_1(id));
        features.Fk5DgUPqqwh9Jls_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var KRJErwIDFjZVDr_query;
                    KRJErwIDFjZVDr_query = qSketchRegion(id + "F963HRcLm3oc33H_1", true);
                    var QxDQXcfLvskrBj_query;
                    QxDQXcfLvskrBj_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "Fk5DgUPqqwh9Jls_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([KRJErwIDFjZVDr_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([QxDQXcfLvskrBj_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fk5DgUPqqwh9Jls_1(id));
        features.FLvm8RQuTeCiqfB_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xLHbpMgsiBCqHN_query;
                    xLHbpMgsiBCqHN_query = qSketchRegion(id + "FaD1JJyNZ3MXGNT_1", true);
                    var RCVQtrbwPAdTbr_query;
                    RCVQtrbwPAdTbr_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 5" }
                    extrude(context, id + "FLvm8RQuTeCiqfB_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([xLHbpMgsiBCqHN_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([RCVQtrbwPAdTbr_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FLvm8RQuTeCiqfB_1(id));
        features.FLAFDcZzkfoe413_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var mvHRpUJorWsaro_query;
                    mvHRpUJorWsaro_query = qSketchRegion(id + "FLuMBW4YtJ6bHbS_1", true);
                    var lKegYWYiNWFWUH_query;
                    lKegYWYiNWFWUH_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 6" }
                    extrude(context, id + "FLAFDcZzkfoe413_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([mvHRpUJorWsaro_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([lKegYWYiNWFWUH_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FLAFDcZzkfoe413_1(id));
        features.FCZKuya27e2dCdN_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ejbSyWJqwwBtvG_query;
                    ejbSyWJqwwBtvG_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottomR4R5R6R7S7$isStartTR8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 10" }
                    chamfer(context, id + "FCZKuya27e2dCdN_1", { "entities" : qUnion([ejbSyWJqwwBtvG_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FCZKuya27e2dCdN_1(id));
        features.F25OK9TCXhXJGwR_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VQzopvsdlSzQCl_query;
                    VQzopvsdlSzQCl_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var DpjltDcrSzDaot_query;
                    DpjltDcrSzDaot_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "F25OK9TCXhXJGwR_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([VQzopvsdlSzQCl_query, DpjltDcrSzDaot_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.F25OK9TCXhXJGwR_1(id));
        features.F4vINiLWPfeliw6_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF4vINiLWPfeliw6_1 = { "ZxiYFp1Z4EPm" : [-0.008799999999999985, 0.01750000000000003, 1.0, 0.0, 2.000000000000001E-4, -1.0], "wSRYMpdQrTbj" : [-0.006199999999999987, 0.01750000000000003, 1.0, 0.0, 2.000000000000001E-4, -1.0], "w3yXBtFRR6Sf" : [0.006200000000000011, 0.01750000000000003, 1.0, 0.0, 2.000000000000001E-4, -1.0], "vDIaDDEhSPdj" : [0.008800000000000016, 0.01750000000000003, 1.0, 0.0, 2.000000000000001E-4, -1.0], "SyCSIq9ZJuei" : [0.008800000000000002, -0.017499999999999995, 1.0, 0.0, 2.000000000000001E-4, -1.0], "iJOJAkWtJSrf" : [0.006200000000000004, -0.017499999999999995, 1.0, 0.0, 2.000000000000001E-4, -1.0], "p72FlY12XiXU" : [-0.00619999999999999, -0.017499999999999995, 1.0, 0.0, 2.000000000000001E-4, -1.0], "TbSRVDMKdD4a" : [-0.008799999999999995, -0.017499999999999995, 1.0, 0.0, 2.000000000000001E-4, -1.0] };
                    {
                    }
                    var YbgmyYpngbvqkz_query;
                    YbgmyYpngbvqkz_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "F4vINiLWPfeliw6_1", { "sketchPlane" : qUnion([YbgmyYpngbvqkz_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "ZxiYFp1Z4EPm", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "wSRYMpdQrTbj", { "construction" : false, "index" : "2" });
                    skCircle(sketch, "w3yXBtFRR6Sf", { "construction" : false, "index" : "3" });
                    skCircle(sketch, "vDIaDDEhSPdj", { "construction" : false, "index" : "4" });
                    skCircle(sketch, "SyCSIq9ZJuei", { "construction" : false, "index" : "5" });
                    skCircle(sketch, "iJOJAkWtJSrf", { "construction" : false, "index" : "6" });
                    skCircle(sketch, "p72FlY12XiXU", { "construction" : false, "index" : "7" });
                    skCircle(sketch, "TbSRVDMKdD4a", { "construction" : false, "index" : "8" });
                    {
                        var ScCFiuMWMOUVFB_query;
                        ScCFiuMWMOUVFB_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.5$6F1DqHPtcgIUbottomstart",id);
                        skConstraint(sketch, "ZxiYFp1Z4EPm.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "ZxiYFp1Z4EPm.center", "externalSecond" : qUnion([ScCFiuMWMOUVFB_query]) });
                    }
                    {
                        var iGxnoBnklWcZlA_query;
                        iGxnoBnklWcZlA_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.3$6F1DqHPtcgIUbottomend",id);
                        skConstraint(sketch, "wSRYMpdQrTbj.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "wSRYMpdQrTbj.center", "externalSecond" : qUnion([iGxnoBnklWcZlA_query]) });
                    }
                    {
                        var dDyrmUJhgQaUMr_query;
                        dDyrmUJhgQaUMr_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.5$t5CkKM1UjRaYbottomstart",id);
                        skConstraint(sketch, "w3yXBtFRR6Sf.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "w3yXBtFRR6Sf.center", "externalSecond" : qUnion([dDyrmUJhgQaUMr_query]) });
                    }
                    {
                        var OXNyxgOMitJMoD_query;
                        OXNyxgOMitJMoD_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.3$t5CkKM1UjRaYbottomend",id);
                        skConstraint(sketch, "vDIaDDEhSPdj.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "vDIaDDEhSPdj.center", "externalSecond" : qUnion([OXNyxgOMitJMoD_query]) });
                    }
                    {
                        var vuwvTqoLKXCotu_query;
                        vuwvTqoLKXCotu_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.3$t5CkKM1UjRaYtopend",id);
                        skConstraint(sketch, "SyCSIq9ZJuei.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "SyCSIq9ZJuei.center", "externalSecond" : qUnion([vuwvTqoLKXCotu_query]) });
                    }
                    {
                        var MVyyPbrBvYbnyI_query;
                        MVyyPbrBvYbnyI_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.5$t5CkKM1UjRaYtopstart",id);
                        skConstraint(sketch, "iJOJAkWtJSrf.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "iJOJAkWtJSrf.center", "externalSecond" : qUnion([MVyyPbrBvYbnyI_query]) });
                    }
                    {
                        var xNpySUFWyHKuzG_query;
                        xNpySUFWyHKuzG_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.3$6F1DqHPtcgIUtopend",id);
                        skConstraint(sketch, "p72FlY12XiXU.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "p72FlY12XiXU.center", "externalSecond" : qUnion([xNpySUFWyHKuzG_query]) });
                    }
                    {
                        var PqTrucmMCqoykU_query;
                        PqTrucmMCqoykU_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.5$6F1DqHPtcgIUtopstart",id);
                        skConstraint(sketch, "TbSRVDMKdD4a.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "TbSRVDMKdD4a.center", "externalSecond" : qUnion([PqTrucmMCqoykU_query]) });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.0", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "vDIaDDEhSPdj" });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.1", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "TbSRVDMKdD4a" });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.2", { "constraintType" : ConstraintType.EQUAL, "index" : "3", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "w3yXBtFRR6Sf" });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.3", { "constraintType" : ConstraintType.EQUAL, "index" : "4", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "p72FlY12XiXU" });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.4", { "constraintType" : ConstraintType.EQUAL, "index" : "5", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "iJOJAkWtJSrf" });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.5", { "constraintType" : ConstraintType.EQUAL, "index" : "6", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "wSRYMpdQrTbj" });
                    }
                    {
                        skConstraint(sketch, "3nOjGIWU4y1K.6", { "constraintType" : ConstraintType.EQUAL, "index" : "7", "name" : "", "localFirst" : "SyCSIq9ZJuei", "localSecond" : "ZxiYFp1Z4EPm" });
                    }
                    {
                        skConstraint(sketch, "RrBcoEhxKimP", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "ZxiYFp1Z4EPm", "length" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "labelRatio" : 7.779320911365185, "labelAngle" : 2.930304100061494 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessF4vINiLWPfeliw6_1);
                    skSolve(sketch);
                }
            };
        try(features.F4vINiLWPfeliw6_1(id));
        features.FbATKNo1TTs305k_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VoBciIVBcVXmcU_query;
                    VoBciIVBcVXmcU_query = qSketchRegion(id + "F4vINiLWPfeliw6_1", true);
                    var oswfIFaBuzLEjd_query;
                    oswfIFaBuzLEjd_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 7" }
                    extrude(context, id + "FbATKNo1TTs305k_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([VoBciIVBcVXmcU_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([oswfIFaBuzLEjd_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FbATKNo1TTs305k_1(id));
        features.FURpyyBk66FuMnj_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFURpyyBk66FuMnj_1 = { "msdjgGbJJV0e" : [-0.009000000000000005, -0.017, 1.0, 0.0, 3.0E-4, -1.0], "wCt9yvCfZM13" : [0.009000000000000001, -0.017, 1.0, 0.0, 3.0E-4, -1.0], "JO3X4iLXZdbH" : [0.009000000000000008, 0.017, 1.0, 0.0, 3.0E-4, -1.0], "h9Ov8HasuwIY" : [-0.008999999999999998, 0.017, 1.0, 0.0, 3.0E-4, -1.0] };
                    {
                    }
                    var FhxfrZQoOYFgLk_query;
                    FhxfrZQoOYFgLk_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "FURpyyBk66FuMnj_1", { "sketchPlane" : qUnion([FhxfrZQoOYFgLk_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "msdjgGbJJV0e", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "wCt9yvCfZM13", { "construction" : false, "index" : "2" });
                    skCircle(sketch, "JO3X4iLXZdbH", { "construction" : false, "index" : "3" });
                    skCircle(sketch, "h9Ov8HasuwIY", { "construction" : false, "index" : "4" });
                    {
                        var xOgYOTambSYnqw_query;
                        xOgYOTambSYnqw_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.5$FMUwl2gnhS9stopstart",id);
                        skConstraint(sketch, "msdjgGbJJV0e.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "msdjgGbJJV0e.center", "externalSecond" : qUnion([xOgYOTambSYnqw_query]) });
                    }
                    {
                        var ycReaEmaIrLuFE_query;
                        ycReaEmaIrLuFE_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.3$FMUwl2gnhS9stopend",id);
                        skConstraint(sketch, "wCt9yvCfZM13.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "wCt9yvCfZM13.center", "externalSecond" : qUnion([ycReaEmaIrLuFE_query]) });
                    }
                    {
                        var naBOQnywwEaoaD_query;
                        naBOQnywwEaoaD_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.3$FMUwl2gnhS9sbottomend",id);
                        skConstraint(sketch, "JO3X4iLXZdbH.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "JO3X4iLXZdbH.center", "externalSecond" : qUnion([naBOQnywwEaoaD_query]) });
                    }
                    {
                        var SmsEOXIKAeSGIQ_query;
                        SmsEOXIKAeSGIQ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F7uDK6L4laPfNyg_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.5$FMUwl2gnhS9sbottomstart",id);
                        skConstraint(sketch, "h9Ov8HasuwIY.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "h9Ov8HasuwIY.center", "externalSecond" : qUnion([SmsEOXIKAeSGIQ_query]) });
                    }
                    {
                        skConstraint(sketch, "OYzlDeU6Mak6.0", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "msdjgGbJJV0e", "localSecond" : "h9Ov8HasuwIY" });
                    }
                    {
                        skConstraint(sketch, "OYzlDeU6Mak6.1", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "msdjgGbJJV0e", "localSecond" : "wCt9yvCfZM13" });
                    }
                    {
                        skConstraint(sketch, "OYzlDeU6Mak6.2", { "constraintType" : ConstraintType.EQUAL, "index" : "3", "name" : "", "localFirst" : "msdjgGbJJV0e", "localSecond" : "JO3X4iLXZdbH" });
                    }
                    {
                        skConstraint(sketch, "vS90LdVrnmOl", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "wCt9yvCfZM13", "length" : { 'value' : try(0.6 * millimeter), 'expression' : "0.6 mm" }.value, "labelRatio" : 17.643257508044712, "labelAngle" : 0.043113677565521015 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFURpyyBk66FuMnj_1);
                    skSolve(sketch);
                }
            };
        try(features.FURpyyBk66FuMnj_1(id));
        features.FGCXq8L5fNniQy4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var XuenCeKVgAwNPc_query;
                    XuenCeKVgAwNPc_query = qSketchRegion(id + "FURpyyBk66FuMnj_1", true);
                    var iMZLBOUpvujEBO_query;
                    iMZLBOUpvujEBO_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 8" }
                    extrude(context, id + "FGCXq8L5fNniQy4_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([XuenCeKVgAwNPc_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([iMZLBOUpvujEBO_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FGCXq8L5fNniQy4_1(id));
        features.FqUCq6PUZhDo5xc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CvIlDNIVUxFDaV_query;
                    CvIlDNIVUxFDaV_query=qCompressed(1.0,"&299$eJx9UUtz2jAQ/jPbIwzyi/go23JwEgyV3CScPLIlsBqwjC1K+PeVoc1M05nctNr9XrvfIh++n2R/WfqsAiF79UuKtNcH7MSzZcCQA0IN/FCp3YkbpduEG47R0vm/U1w6yZALK5rdZzl+KhOyJnlC8njDQtC92qmW7wfsWWKfcZCtUeYyoiIO5KNgHpDknlg3jRqM7m+fdxBTgotslduG7mR/lcxE5EAmMGIITQNI39ZO66Rn8/zSPWyLcnZWvVx1Vv04RrwSCWCPpIgXJcmLrNgwCcObNHVzM5AJVluiIBdi2UaoLVhYaWP0YfRMfRrQOb2jIa1oTQWVbILcqQtGd1/0PdjLrfliwAe7m8ZQP57b8CmOyTjE5qAGZnhvUhrG9S1jCCk9rnbukJzZ68+M4HKmO/Ju+pOQtB63hNflyHCVQ+OhqENd6mH0r4G/hBMJaRi4C1o/HVxdu+6iRH+s1dMJ4rD12Oa1HXSzEY8WjvgnPNratfvJ7sf6eDw34cN+GAnsedkLWRdXL59UJ04wndskldZ7yVvdRbeHRYWQ5QWhjMTFb5xb0M4=",id);
                    var vWHLQxicAaxaDe_query;
                    vWHLQxicAaxaDe_query=qCompressed(1.0,"&299$eJx9UUtz2jAQ/jPbIwzyC3yUbTk4CYZKahNOHtsSWA1YxhYl/PvK0Ham6UxuWu1+r90vkQ9fz7K/rnxWgZC9+ilF2usjduLZKmDIAaGG8lip/bk0SrdJaUqMVs7/HX7tJEMurGn2kOX4uUjIhuQJyeMtC0H3aq/a8jBgzxL7rATZGmWuIyoqgfwtmAckeSDWTaMGo/v75wJiSjDP1rlt6E72N8lMRA5kAiOG0DSA9G3jtE56Md9fuscdL2YX1ct1Z9VPY8QbkQD2RHi8LEjOM75lEoY3aermbiATrLZEQS7Eqo1Qy1lYaWP0cfRMfRrQOV3QkFa0poJKNkHu1AWju0/6Hhzkznwy4IPdTWOoH89t+BTHZBxic1ADM2VvUhrG9T1jCCk9rffukFzY64+M4GKmO/Ju+rOQtB63hDfFyHCTQ+OhqENd6mH0r4E/hBMJaRi4S1o/H11du+6yQL+t1dMJWsDOY9vXdtDNVjxZOCo/4NHOrt1P9t82p9OlCR8Pw0hgz8teyIbfvHxQnTjBdG6TVFofZNnqLro/LCqELOeEMhLzX4jR0KU=",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "FqUCq6PUZhDo5xc_1", { "entities" : qUnion([CvIlDNIVUxFDaV_query, vWHLQxicAaxaDe_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FqUCq6PUZhDo5xc_1(id));
        features.FzDKNNGCYAEnATS_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dxSLMdhpfaHwWT_query;
                    dxSLMdhpfaHwWT_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9topC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var cSfpDAEBQJgEPC_query;
                    cSfpDAEBQJgEPC_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9topC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "FzDKNNGCYAEnATS_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([dxSLMdhpfaHwWT_query, cSfpDAEBQJgEPC_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FzDKNNGCYAEnATS_1(id));
        features.FilXBXbyZ0G6t61_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ajRIsfaDoMzfqJ_query;
                    ajRIsfaDoMzfqJ_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$6NddMnB1nTS9leftR4R5R6R7S7$isStartFR8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "FilXBXbyZ0G6t61_1", { "entities" : qUnion([ajRIsfaDoMzfqJ_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FilXBXbyZ0G6t61_1(id));
        features.FV0NHB62eZkgMJo_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var kqbNMTZUHYShOE_query;
                    kqbNMTZUHYShOE_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9topR4R5R6R7S7$isStartTR8CbA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "FV0NHB62eZkgMJo_1", { "entities" : qUnion([kqbNMTZUHYShOE_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FV0NHB62eZkgMJo_1(id));
        features.FkcW8O9sWLtXxal_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var mhwIkoGvrWxfce_query;
                    mhwIkoGvrWxfce_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLuMBW4YtJ6bHbS_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$maWhVm5q5aJXR5R6R7R8S7$isStartTR9CcA1S11.9$FLAFDcZzkfoe413_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    var efYBuVuoDSpdLj_query;
                    efYBuVuoDSpdLj_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLuMBW4YtJ6bHbS_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$SVmpon8By6A5R5R6R7R8S7$isStartTR9CcA1S11.9$FLAFDcZzkfoe413_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FkcW8O9sWLtXxal_1", { "entities" : qUnion([mhwIkoGvrWxfce_query, efYBuVuoDSpdLj_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FkcW8O9sWLtXxal_1(id));
        features.FVNqn194mG350iy_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var GUXzrjRZYxQQgC_query;
                    GUXzrjRZYxQQgC_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$t5CkKM1UjRaYtopR5R6R7R8S7$isStartFR9CcA1S11.9$FumQQ5WxF9TzEul_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var iYTpDKpIUxMhYF_query;
                    iYTpDKpIUxMhYF_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6F1DqHPtcgIUtopR5R6R7R8S7$isStartFR9CcA1S11.9$FumQQ5WxF9TzEul_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var jvQfWMRNOnXnwG_query;
                    jvQfWMRNOnXnwG_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$t5CkKM1UjRaYbottomR5R6R7R8S7$isStartFR9CcA1S11.9$FumQQ5WxF9TzEul_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var TzlMEsgtfeTjdf_query;
                    TzlMEsgtfeTjdf_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6F1DqHPtcgIUbottomR5R6R7R8S7$isStartFR9CcA1S11.9$FumQQ5WxF9TzEul_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "FVNqn194mG350iy_1", { "entities" : qUnion([GUXzrjRZYxQQgC_query, iYTpDKpIUxMhYF_query, jvQfWMRNOnXnwG_query, TzlMEsgtfeTjdf_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FVNqn194mG350iy_1(id));
        features.F5tLXHrSIR8WgXI_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF5tLXHrSIR8WgXI_1 = { "MF1I6C5NG63Q" : [-0.011000000000000003, 0.031000000000000003, 1.0, 0.0, 0.004, -1.0], "oeiMMbgtNSS2" : [0.011, 0.031000000000000007, 1.0, 0.0, 0.004, -1.0] };
                    {
                    }
                    var KtOxqnNKYKPxwm_query;
                    KtOxqnNKYKPxwm_query=qCompressed(1.0,"&229$eJx9UV1v4jAQ/DN7j1fhQELzmA+Hc68Ebh316L1ETmzALcSpY47j358DUlWpUp+s3VnPzux8S0P4dVL2sox4A1JZ/VfJwppjNvEdEoDUgzg2encSTpsuF04kZBl8RqpLrziZwgrZgpXJY53TNS1zWmbPPAZj9U534jAkM08ccgGqc9pdxl+pAPpe8BnQfEG9lr0enLG35j1kSJOKrUoPmF7Z60om0wCYTAgn5C6C4nUddEFxdk+/+4dtVU/O2qpV77e/jQavRBL4T1plP2paVqx65gqGV+Xa/U0Ak7z1RFEp5bJLSVfxuDHOXY8RYogRzvEeY2ywRYmKfyfTuyk403+Bz+Cgtu6LgRD8bfYOw2zuzRdJRschPgc9cCesKzDO2pvHGAp8W+2mQ37mmxdGk3pievrP2ZNU2I5XStb1lYGMIWHAQ59HTtG/xvpw88CLIOKm4gOrPmzSTXP5M1lELiI18Y724rhV1rOGwNePrPoPc1WwfQ==",id);
                    annotation { "Feature Name" : "Sketch 18" }
                    var sketch = newSketch(context, id + "F5tLXHrSIR8WgXI_1", { "sketchPlane" : qUnion([KtOxqnNKYKPxwm_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skCircle(sketch, "MF1I6C5NG63Q", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "oeiMMbgtNSS2", { "construction" : false, "index" : "2" });
                    {
                        var oCqQsZuoPXJIGM_query;
                        oCqQsZuoPXJIGM_query=qCompressed(1.0,"&295$eJx9Ud2TmjAQ/2e2jzoGROWRj2CxJ2qS6d31hQkkaKoQhHie/32Dtp3pdebestn9fe1+CT3YXWR3W3u0ACE79SZF0uk6cKLJekaRA0L1vC7U/sKN0k3MDQ/Q2vm/w26tpMiFDUmXaRY85THe4izGWfRKfdCd2quGn/pgaok9ykE2RpnbgAo54L8FnQKOl9i6Oaje6O7xuYCI4IClm8w2dCu7u2QqQgdSESCK0HgGyXHrNE5yNd+f21XF8slVdXLTWvXzEPFOJIB+wyz6muOMpeyVSuiP0pSHh4FU0NISzTIh1k2IGkb9Qhuj68Ez8ciMzMmC+KQgJRFE0hFyxy4Y3X7Sn8JJVuaTAQ/sbg6GeNHchk+CCA9DdA6qp4Z3JiF+VD4y+pCQ82bv9vGVvvxMcZBPdIvfTXcRkpTDloJtPjDc5dBwKOIQl0wD9K+BP4QjCQmP0Wp1y36465dlxnL021oJpdoedzWqvENUWCjiH7CoguTprV6Q3YXJSJ2rcADb09JnvGV3Hx8UR443ntsUhdYnyRvdho+HRfmQZgwTiiP2C4Ihz8s=",id);
                        skConstraint(sketch, "MF1I6C5NG63Q.centerSnap0", { "constraintType" : ConstraintType.CONCENTRIC, "index" : "1", "name" : "", "localFirst" : "MF1I6C5NG63Q.center", "externalSecond" : qUnion([oCqQsZuoPXJIGM_query]) });
                    }
                    {
                        var SgAeswZHVRrJnJ_query;
                        SgAeswZHVRrJnJ_query=qCompressed(1.0,"&295$eJx9UUtz2jAQ/jPbIwyyMeCjHzI1jW0iqSXpxSNbApSAZWwRwr+vDG1nms7kptXu99r9EnrweJbdNfNoBUJ26k2KpNPHwIkm2YwiB4Tq+bFSuzM3SjcxNzxAmfN/h11bSZELBUmXaR48lDFe4zzGefRMfdCd2qmGH/pgaok9ykE2RpnrgAo54L8FnQKOl9i62ave6O7+uYCI4IClRW4bupXdTTIVoQOpCBBFaDyD5HXtNE5yMT827WrLyslFdbJorfppiHgjEkC/YRZ9LXHOUvZMJfSv0tT7u4FU0NoSzXIhsiZEDaN+pY3Rx8Ez8ciMzMmC+KQiNRFE0hFyxy4Y3X7Sn8JBbs0nAx7Y3ewN8aK5DZ8EER6G6BxUTw3vTEL8qL5n9CEhp2Ln9vGFPr2kOCgnusXvpjsLSephS8G6HBhucmg4FHGIS6YB+tfAH8KRhITHaLW65j/d7GmZsxL9tlbDy6YR79+LbpGs1haK+Acs2kLy8HZckMczk5E6bcMBbE9LN3jNbj4+KI4cbzy3KSqtD5I3ug3vD4vyIc0ZJhRH7BePIs/m",id);
                        skConstraint(sketch, "oeiMMbgtNSS2.centerSnap0", { "constraintType" : ConstraintType.CONCENTRIC, "index" : "2", "name" : "", "localFirst" : "oeiMMbgtNSS2.center", "externalSecond" : qUnion([SgAeswZHVRrJnJ_query]) });
                    }
                    {
                        skConstraint(sketch, "b97fHgNQLsru", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "oeiMMbgtNSS2", "localSecond" : "MF1I6C5NG63Q" });
                    }
                    {
                        skConstraint(sketch, "iwhqvcKotWC3", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "MF1I6C5NG63Q", "length" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "labelRatio" : 1.570056896629782, "labelAngle" : -0.5621609621790185 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessF5tLXHrSIR8WgXI_1);
                    skSolve(sketch);
                }
            };
        try(features.F5tLXHrSIR8WgXI_1(id));
        features.F3zRPMIprWvR2ok_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dYmbtryGwXnfNn_query;
                    dYmbtryGwXnfNn_query = qSketchRegion(id + "F5tLXHrSIR8WgXI_1", true);
                    var vnNtmvpbYdDcwm_query;
                    vnNtmvpbYdDcwm_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 19" }
                    extrude(context, id + "F3zRPMIprWvR2ok_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([dYmbtryGwXnfNn_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([vnNtmvpbYdDcwm_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.F3zRPMIprWvR2ok_1(id));
        features.FN052SA5AYiwDGP_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VlPkWJKMcwiFhL_query;
                    VlPkWJKMcwiFhL_query=qCompressed(1.0,"&295$eJx9Ud2TmjAQ/2e2jzoGROWRj2CxJ2qS6d31hQkkaKoQhHie/32Dtp3pdebestn9fe1+CT3YXWR3W3u0ACE79SZF0uk6cKLJekaRA0L1vC7U/sKN0k3MDQ/Q2vm/w26tpMiFDUmXaRY85THe4izGWfRKfdCd2quGn/pgaok9ykE2RpnbgAo54L8FnQKOl9i6Oaje6O7xuYCI4IClm8w2dCu7u2QqQgdSESCK0HgGyXHrNE5yNd+f21XF8slVdXLTWvXzEPFOJIB+wyz6muOMpeyVSuiP0pSHh4FU0NISzTIh1k2IGkb9Qhuj68Ez8ciMzMmC+KQgJRFE0hFyxy4Y3X7Sn8JJVuaTAQ/sbg6GeNHchk+CCA9DdA6qp4Z3hhE/Kh8ZfUjIebN3+/hKX36mOMgnusXvprsIScphS8E2Hxjucmg4FHGIS6YB+tfAH8KRhITHaLW6ZT/c9csyYzn6ba2EUm2PuxpV3iEqLBTxD1hUQfL0Vi/I7sJkpM5VOIDtaekz3rK7jw+KI8cbz22KQuuT5I1uw8fDonxIM4YJxRH7BY9Pz9k=",id);
                    var oYBBIxvlyXyMNG_query;
                    oYBBIxvlyXyMNG_query=qCompressed(1.0,"&295$eJx9UUtz2jAQ/jPbIwyyMeCjHzI1jW0iqSXpxSNbApSAZWwRwr+vDG1nms7kptXu99r9EnrweJbdNfNoBUJ26k2KpNPHwIkm2YwiB4Tq+bFSuzM3SjcxNzxAmfN/h11bSZELBUmXaR48lDFe4zzGefRMfdCd2qmGH/pgaok9ykE2RpnrgAo54L8FnQKOl9i62ave6O7+uYCI4IClRW4bupXdTTIVoQOpCBBFaDyD5HXtNE5yMT827WrLyslFdbJorfppiHgjEkC/YRZ9LXHOUvZMJfSv0tT7u4FU0NoSzXIhsiZEDaN+pY3Rx8Ez8ciMzMmC+KQiNRFE0hFyxy4Y3X7Sn8JBbs0nAx7Y3ewN8aK5DZ8EER6G6BxUTw3vDCN+VN8z+pCQU7Fz+/hCn15SHJQT3eJ3052FJPWwpWBdDgw3OTQcijjEJdMA/WvgD+FIQsJjtFpd859u9rTMWYl+W6vhZdOI9+9Ft0hWawtF/AMWbSF5eDsuyOOZyUidtuEAtqelG7xmNx8fFEeON57bFJXWB8kb3Yb3h0X5kOYME4oj9gucUM/0",id);
                    var ewpYpTfhmYdwIc_query;
                    ewpYpTfhmYdwIc_query=qCompressed(1.0,"&2ee$eJx9ktty2jAQhl9GvSSDbGzwpQ8yUYuNs9IU0huPDwJcwHJkEUqfvjJOO820kxudVvvv/2n1KXDQ00WoW+KwEtVCNa+ijpU8+1Y4TVyYDiPDFqqbvjiXzf5S6Ea2UaELHyfWvxF+6wTDNloDXdLUX+URyUgakTR8Zh6Sqtk3bXHq/ZkRdliBRKsbfRuyggKRPxs2QyRaEuPp0PRaqvFwgUIgPqfr1ARkJ9S9JK0DC9HaxwzjBxfFx8xqrfiqv266zzueT6+NEuvOVH8ZQO9CNWJfCA8fc5Jyyp+ZQP1R6OowGqA1q4yQm9Z10ga45cwrpdbyPHgGB1yYwwI8KKGCGgSbYPvBRlp2H8Rn6CR2+oMLDjJvc9DghHMDH/shGS6xOWp6pgulY/DCamT0UAwv673dR1e2/U6Jn09lR35odakFVMMr+Vl+V8BDk8BijulHRMDMUpkmR5YxgYvRxV+qzWkbbMvbt+nS1S7OsSE6FOedUEbVQSxbUX4neJMFG2Y+fs/0W20iUOzo1fZRMQqLzX5Lc/xGW6EkxtQNnXTp2k//cTLBOxTbPyFLaKc2r2DJ45BsfgvbkIyPaO8rTqzyYW4QSilPomhlF4wLk+UhmnLDTkL+C/W96Sw=",id);
                    var pqUKnveWCKeYjq_query;
                    pqUKnveWCKeYjq_query=qCompressed(1.0,"&2ee$eJx9ktty2jAQhl9GvYRBNjb40geZqMXGXXkK6Y3HBwEqYDmySEKfvjJOO820kxudVvvv/2n1KXDQ1ytXt8RhFWq4Es+8iZW8+FY4S1yYDSPDFmpEX14qcbiWWsg2KnXp48T6N5LfOs6wjTZAVzT110VEMpJGJA0fmYekEgfRlufenxthh5WIt1ro25AVlIj82bA5ItGKGE9H0WupxsMlCoH4Od2kJiA7ru4laRNYiDY+ZhhPXRSfMqu14hf9bdt93ufF7EUovulM9acB9C7UIPaF5OFDQdKc5o+Mo/7EdX0cDdCG1UbITZsmaQPc5syrpNbyMngGB1xYwBI8qKCGBjibYHtqIy27D+JzdOZ7/cEFB5m3OWpwwoWBj/2QDJfYAome6VLpGLywHhk9FMPT5mD30Qvb/aDEL2ayI69aXRsO9fBKflbcFfDQJLCYY/oRETCzVKbJkWVM4HJ08ZeqOO+CXXX7Plu52sUFNkTH8rLnyqg6iGVrmt8J3mTBhrmP3zP9VptwFDt6vXtQjMJye9jRAr/R1khykSTVQaeM/c/JBO9RbP+ELKGd2j6DJU9DsvktbEuyfER7X3FiVdOFQaikPPOylV0wLkyWh2iaG3YS5r8Af1zqXA==",id);
                    var xyKGgNwskOvIMA_query;
                    xyKGgNwskOvIMA_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F5tLXHrSIR8WgXI_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$oeiMMbgtNSS2R5R6R7R8S7$isStartFR9CcA1S11.9$F3zRPMIprWvR2ok_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    var tldGDEvrAOgvba_query;
                    tldGDEvrAOgvba_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F5tLXHrSIR8WgXI_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$MF1I6C5NG63QR5R6R7R8S7$isStartFR9CcA1S11.9$F3zRPMIprWvR2ok_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    var AfnOZbVmnVwcAl_query;
                    AfnOZbVmnVwcAl_query=qCompressed(1.0,"&255$eJxlUN1y4iAUfhn20k5JTDSXCSGWronxwIzamwwmVBmrpBjddZ9+iZntuNMLGODw/f5IArS8KHvLA75FjbL6qprMmmPskec8gOd+59hDjT7L41bvLrLT5pTKTsY4975PxK1VHPtoAWzGinhepbSkRUoLsuERMlbv9El+nGN8J5ZInTrd3XpUIhH9uvAxoumMOk97fe6MHR6niACNBVsUbmBaZe+SrEk8xJoYc4yfQpTJFL++3oo3P1/PClHhX9qqRevUP/ugd6IG8Z9UkJeKFoKJDVfofFBdvR8MsIbXqNblYXnE78GebCEgE+coiwmFCUwhIvWgFqFsfj1OYXkRiujP96TCpqW/O3tpFNQuHl/RUlR3YAB4/IAe4eBp4gi2xnwoeTJtMhwcbIzIoty4gkLAfcvggQ/joTJHE/7vYaRQFnTz9YvlDKar3ZpVGGpoQLkUeYZZSIJiFvrLLwd8gvSZd9J22QMNdtX5f6DMWWtXV/DMoefpO4/LfwkepUdeD4rcksj9ixArBAVOifgLTT+5kw==",id);
                    var OzpjrVVXecqVYD_query;
                    OzpjrVVXecqVYD_query=qCompressed(1.0,"&255$eJxlUN2SmjAUfpn00p0NisIlhODGCrIndNTeMBFSN92VsCHatU/fINMdO71IJsnJ9/sl9tHzWZpr5vMDaqRRF9mkRp8ijzxmPjwOO8cealQvTgd1PAurdJsIKyKcef9PymsnOZ6iDbAly6N1ldCC5gnNyZ6HSBt1VK146yN8IxZItlbZ64CKBaKfFz5DNFlS5+lF9Vab8TFABGhUsk3uBrqT5ibJmthDrIkwx/hhjlKR4NXqmn+fZrtlXlb4lzJy0zn19yHojahB/CstyVNF85KVey5R/ypt/TIaYA2v0c9t23x825ggXRXgk4VzlEaEwgICCEk9qoUoXV9OATyfS0nU+4+4wrqjH9acGwm1i8e3tCirG9AHPLtDT7D/sHAEB63fpGh1F48HB5shsin2rqA54KFl8GAKs7EyRzP/18NEotS3692T4QyC7XHHKgw1NCBdCi1Vlh2ONufc+3TAF0j13Apj0zsa7Kqb/oYiY53ZXsDTrwPP0HlU/E1wLz3xBlDolkDuX4hYXlLglJR/APTRut4=",id);
                    annotation { "Feature Name" : "Chamfer 21" }
                    chamfer(context, id + "FN052SA5AYiwDGP_2", { "entities" : qUnion([VlPkWJKMcwiFhL_query, oYBBIxvlyXyMNG_query, ewpYpTfhmYdwIc_query, pqUKnveWCKeYjq_query, xyKGgNwskOvIMA_query, tldGDEvrAOgvba_query, AfnOZbVmnVwcAl_query, OzpjrVVXecqVYD_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FN052SA5AYiwDGP_2(id));
        features.FS3DCRn3qdfucHn_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFS3DCRn3qdfucHn_0 = { "jM3UcAqncimu.bottom" : [5.883732810616485E-4, 0.0439, 1.0, 0.0, -0.02308837328106165, 0.021911626718938336], "jM3UcAqncimu.top" : [5.883732810616493E-4, -0.019099999999999992, 1.0, 0.0, -0.023088373281061645, 0.021911626718938346], "jM3UcAqncimu.left" : [-0.022499999999999996, -0.017225749132381733, 6.123233995736766E-17, -1.0, -0.061125749132381724, 0.0018742508676182663], "jM3UcAqncimu.right" : [0.0225, -0.013910217041922758, 6.123233995736766E-17, -1.0, -0.05781021704192276, 0.005189782958077234], "kc9NPdAUpB7e" : [0.0, -0.009499999999999998, 1.6653345369377348E-16, -1.0, -0.009499999999999998, 0.009599999999999994] };
                    {
                    }
                    var AQZkCnINKdGZEJ_query;
                    AQZkCnINKdGZEJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 9" }
                    var sketch = newSketch(context, id + "FS3DCRn3qdfucHn_0", { "sketchPlane" : qUnion([AQZkCnINKdGZEJ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "jM3UcAqncimu.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "jM3UcAqncimu.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "jM3UcAqncimu.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "jM3UcAqncimu.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "kc9NPdAUpB7e", { "construction" : true, "index" : "5" });
                    {
                        skConstraint(sketch, "jM3UcAqncimu.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "jM3UcAqncimu.top", "localSecond" : "jM3UcAqncimu.left" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "jM3UcAqncimu.bottom", "localSecond" : "jM3UcAqncimu.top" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "jM3UcAqncimu.left", "localSecond" : "jM3UcAqncimu.right" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "jM3UcAqncimu.top" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "jM3UcAqncimu.bottom.start", "localSecond" : "jM3UcAqncimu.left.start" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "jM3UcAqncimu.bottom.end", "localSecond" : "jM3UcAqncimu.right.start" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "jM3UcAqncimu.top.start", "localSecond" : "jM3UcAqncimu.left.end" });
                    }
                    {
                        skConstraint(sketch, "jM3UcAqncimu.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "jM3UcAqncimu.top.end", "localSecond" : "jM3UcAqncimu.right.end" });
                    }
                    {
                        var JgVQBsMZVlLxIg_query;
                        JgVQBsMZVlLxIg_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9top",id);
                        skConstraint(sketch, "m0FIi9ZgJ9Dv", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([JgVQBsMZVlLxIg_query]), "localSecond" : "jM3UcAqncimu.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.8 * millimeter), 'expression' : "0.8 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : -0.3875605349148754, "labelDistance" : 0.03853585943579674 * meter });
                    }
                    {
                        var cxzVYSBTYVhrQk_query;
                        cxzVYSBTYVhrQk_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "kc9NPdAUpB7e.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "kc9NPdAUpB7e.start", "externalSecond" : qUnion([cxzVYSBTYVhrQk_query]) });
                    }
                    {
                        skConstraint(sketch, "kc9NPdAUpB7e.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "kc9NPdAUpB7e.end", "localEntity2" : "jM3UcAqncimu.top" });
                    }
                    {
                        skConstraint(sketch, "zoKURuF8CKl7", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "kc9NPdAUpB7e" });
                    }
                    {
                        skConstraint(sketch, "BzpdFQ9fqUUg", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "jM3UcAqncimu.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(63 * millimeter), 'expression' : "63 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6673557287727008, "labelDistance" : -0.01184827287135369 * meter });
                    }
                    {
                        skConstraint(sketch, "ECUphKWkC95V", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "jM3UcAqncimu.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(45 * millimeter), 'expression' : "45 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.577730857039485, "labelDistance" : -0.006761799991130828 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFS3DCRn3qdfucHn_0);
                    skSolve(sketch);
                }
            };
        try(features.FS3DCRn3qdfucHn_0(id));
        features.FNxBJsvJWJEWR1G_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var IFHjnYJCWUstCO_query;
                    IFHjnYJCWUstCO_query = qSketchRegion(id + "FS3DCRn3qdfucHn_0", true);
                    var ctHeoyECnBeDwa_query;
                    ctHeoyECnBeDwa_query = qConstructionFilter(qBodyType(qCreatedBy(id + "FS3DCRn3qdfucHn_0", EntityType.EDGE), BodyType.WIRE), ConstructionObject.NO);
                    var AWSCviYrfTwWgR_query;
                    AWSCviYrfTwWgR_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx2DgHoMEGzaAjZh2npigomaqoSGONa/L+hML53x+N7u27e7D1EAbydlL1nIkQdSd+JY6+1JOG2aRDiBUeb9R8pLqziaQMHogub4tUrIkuQJyeMVn4OxeqsbceiwH4+zgAtQjdPuMlxFAsjfwH0gyYLwGna6c8beljOIGcElLfIeMK2y15dURh5QiRFHaBRCul96jZee3ftH+7wpq/FZW1W0/ffvIc5VSAJ/IWX8VJG8pOWKK+j2yq13NwNU8nUvFOZSZk2EmpLPa+OcOQ6emc8CFrIpmzHBarZmkj8ibzQBZ9o7uA8HtXF3CAH03ewc8+OwD5/imAwkPgXdcSesS9ksrm8Z55Cy72I76ZIz//yiBFdj05IfZ09SsXpoCS+rQeEX976Rdw==",id);
                    var iliJClpkIonYVU_query;
                    iliJClpkIonYVU_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 9" }
                    extrude(context, id + "FNxBJsvJWJEWR1G_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([IFHjnYJCWUstCO_query]), "surfaceEntities" : qUnion([ctHeoyECnBeDwa_query]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(11 * millimeter), 'expression' : "11 mm" }.value, "endBoundEntityFace" : qUnion([AWSCviYrfTwWgR_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([iliJClpkIonYVU_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FNxBJsvJWJEWR1G_1(id));
        features.Fu3z5rwSxVIsAto_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFu3z5rwSxVIsAto_1 = { "J49JwAMk2Tz0.bottom" : [-1.2127102273903033E-4, 0.030500000000000006, 1.0, 0.0, -0.016978728977260972, 0.017221271022739036], "J49JwAMk2Tz0.top" : [-1.2127102273901992E-4, -0.018299999999999993, 1.0, 0.0, -0.01697872897726098, 0.017221271022739022], "J49JwAMk2Tz0.left" : [-0.0171, 0.005524953054486531, 6.123233995736766E-17, -1.0, -0.024975046945513474, 0.023824953054486522], "J49JwAMk2Tz0.right" : [0.017100000000000004, 0.0052249530544865325, 6.123233995736766E-17, -1.0, -0.025275046945513475, 0.023524953054486528], "z7FS6cmDDrjO" : [-0.01574608447999123, 0.029, -1.0, -1.2246467991473532E-16, 0.0012539155200087665, 0.0013539155200087694], "kyauG35BU4Xh" : [-0.017000000000000005, 0.02789124321000753, -1.8369701987210297E-16, 1.0, 0.0011087567899924732, 0.002608756789992478], "2pItv84On1GP" : [0.015764287217115584, -0.018299999999999993, 1.0, 0.0, 0.001235712782884417, 0.0013357127828844198] };
                    {
                    }
                    var qPejcbrSkdscjJ_query;
                    qPejcbrSkdscjJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 10" }
                    var sketch = newSketch(context, id + "Fu3z5rwSxVIsAto_1", { "sketchPlane" : qUnion([qPejcbrSkdscjJ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "J49JwAMk2Tz0.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "J49JwAMk2Tz0.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "J49JwAMk2Tz0.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "J49JwAMk2Tz0.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "z7FS6cmDDrjO", { "construction" : true, "index" : "5" });
                    skLineSegment(sketch, "kyauG35BU4Xh", { "construction" : true, "index" : "6" });
                    skLineSegment(sketch, "2pItv84On1GP", { "construction" : true, "index" : "7" });
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "J49JwAMk2Tz0.top", "localSecond" : "J49JwAMk2Tz0.left" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "J49JwAMk2Tz0.bottom", "localSecond" : "J49JwAMk2Tz0.top" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "J49JwAMk2Tz0.left", "localSecond" : "J49JwAMk2Tz0.right" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "J49JwAMk2Tz0.top" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "J49JwAMk2Tz0.bottom.start", "localSecond" : "J49JwAMk2Tz0.left.start" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "J49JwAMk2Tz0.bottom.end", "localSecond" : "J49JwAMk2Tz0.right.start" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "J49JwAMk2Tz0.top.start", "localSecond" : "J49JwAMk2Tz0.left.end" });
                    }
                    {
                        skConstraint(sketch, "J49JwAMk2Tz0.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "J49JwAMk2Tz0.top.end", "localSecond" : "J49JwAMk2Tz0.right.end" });
                    }
                    {
                        var ZHLlHKLzLjcupc_query;
                        ZHLlHKLzLjcupc_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$6NddMnB1nTS9left",id);
                        skConstraint(sketch, "L3j4sp2t8VTD", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([ZHLlHKLzLjcupc_query]), "localSecond" : "J49JwAMk2Tz0.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 13.914741996434381, "labelDistance" : 0.01355290532019109 * meter });
                    }
                    {
                        var ezrUxxlbkhcoRf_query;
                        ezrUxxlbkhcoRf_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6.5$6NddMnB1nTS9bottomstart",id);
                        skConstraint(sketch, "z7FS6cmDDrjO.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "z7FS6cmDDrjO.start", "externalSecond" : qUnion([ezrUxxlbkhcoRf_query]) });
                    }
                    {
                        skConstraint(sketch, "z7FS6cmDDrjO.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "z7FS6cmDDrjO.end", "localSecond" : "J49JwAMk2Tz0.left" });
                    }
                    {
                        skConstraint(sketch, "z7FS6cmDDrjO.endSnap1", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "z7FS6cmDDrjO", "localSecond" : "J49JwAMk2Tz0.left" });
                    }
                    {
                        skConstraint(sketch, "kyauG35BU4Xh.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "kyauG35BU4Xh.start", "localSecond" : "z7FS6cmDDrjO.start" });
                    }
                    {
                        var DPlvbDzdenYmqT_query;
                        DPlvbDzdenYmqT_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottom",id);
                        skConstraint(sketch, "kyauG35BU4Xh.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "3", "name" : "", "localFirst" : "kyauG35BU4Xh", "externalSecond" : qUnion([DPlvbDzdenYmqT_query]) });
                    }
                    {
                        skConstraint(sketch, "kyauG35BU4Xh.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "kyauG35BU4Xh.end", "localSecond" : "J49JwAMk2Tz0.bottom" });
                    }
                    {
                        var SvLImRSiqcDTfl_query;
                        SvLImRSiqcDTfl_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3.3$6NddMnB1nTS9topend",id);
                        skConstraint(sketch, "2pItv84On1GP.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "2pItv84On1GP.start", "externalSecond" : qUnion([SvLImRSiqcDTfl_query]) });
                    }
                    {
                        skConstraint(sketch, "2pItv84On1GP.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "2pItv84On1GP" });
                    }
                    {
                        skConstraint(sketch, "2pItv84On1GP.endSnap1", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "2pItv84On1GP.end", "localSecond" : "J49JwAMk2Tz0.top.end" });
                    }
                    {
                        skConstraint(sketch, "6Rd0KAlvhQ45.1", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "2pItv84On1GP", "localSecond" : "z7FS6cmDDrjO" });
                    }
                    {
                        var PJKtZgsqFWYTeu_query;
                        PJKtZgsqFWYTeu_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9top",id);
                        skConstraint(sketch, "pAFE0ggrrZUB", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "externalFirst" : qUnion([PJKtZgsqFWYTeu_query]), "localSecond" : "J49JwAMk2Tz0.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 2.5680004736551765, "labelDistance" : -0.02674564588462828 * meter });
                    }
                    {
                        skConstraint(sketch, "rYcZ6UlkgkOu", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "kyauG35BU4Xh", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.12340099212461943, "labelDistance" : -0.002657575558474184 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFu3z5rwSxVIsAto_1);
                    skSolve(sketch);
                }
            };
        try(features.Fu3z5rwSxVIsAto_1(id));
        features.FjJe98N2aAkV4PT_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var lRAtkxIdPmIURf_query;
                    lRAtkxIdPmIURf_query = qSketchRegion(id + "Fu3z5rwSxVIsAto_1", true);
                    var ijOdhYuqAHjMMc_query;
                    ijOdhYuqAHjMMc_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 10" }
                    extrude(context, id + "FjJe98N2aAkV4PT_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([lRAtkxIdPmIURf_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([ijOdhYuqAHjMMc_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FjJe98N2aAkV4PT_2(id));
        features.F0QMITcZoXEqNtx_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF0QMITcZoXEqNtx_2 = { "1yy0Rx7ejid8.bottom" : [-9.704140237808568E-5, 0.018000000000000006, 1.0, 0.0, -0.014902958597621918, 0.01509704140237808], "1yy0Rx7ejid8.top" : [-9.704140237809088E-5, -0.018299999999999993, 1.0, 0.0, -0.014902958597621911, 0.015097041402378091], "1yy0Rx7ejid8.left" : [-0.015000000000000003, 0.0034097951813300137, 6.123233995736766E-17, -1.0, -0.014590204818669988, 0.021709795181330007], "1yy0Rx7ejid8.right" : [0.014999999999999998, -0.0035665328377607955, 6.123233995736766E-17, -1.0, -0.0215665328377608, 0.014733467162239198], "GUpgZzz48ahi" : [-0.013988164009545405, 0.018000000000000002, -1.0, -1.2246467991473535E-16, 0.0010118359904545977, 0.0030118359904545994], "Brorhe1iNy2E" : [-0.015000000000000003, 0.025909795181330013, -1.8369701987210297E-16, 1.0, -0.00790979518133001, 0.0030902048186699886], "Cy5PLHGt3BJX" : [0.01389112260716732, 0.018000000000000006, 1.0, 2.4492935982947064E-16, 0.0011088773928326755, 0.0031088773928326773] };
                    {
                    }
                    var TsGnGQUCrPsooi_query;
                    TsGnGQUCrPsooi_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 11" }
                    var sketch = newSketch(context, id + "F0QMITcZoXEqNtx_2", { "sketchPlane" : qUnion([TsGnGQUCrPsooi_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "1yy0Rx7ejid8.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "1yy0Rx7ejid8.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "1yy0Rx7ejid8.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "1yy0Rx7ejid8.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "GUpgZzz48ahi", { "construction" : true, "index" : "5" });
                    skLineSegment(sketch, "Brorhe1iNy2E", { "construction" : true, "index" : "6" });
                    skLineSegment(sketch, "Cy5PLHGt3BJX", { "construction" : true, "index" : "7" });
                    {
                        var RovzmSjualBqPH_query;
                        RovzmSjualBqPH_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$6NddMnB1nTS9top",id);
                        skConstraint(sketch, "1yy0Rx7ejid8.oppositeSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "1yy0Rx7ejid8.top.end", "externalSecond" : qUnion([RovzmSjualBqPH_query]) });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "1yy0Rx7ejid8.top", "localSecond" : "1yy0Rx7ejid8.left" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "1yy0Rx7ejid8.bottom", "localSecond" : "1yy0Rx7ejid8.top" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "1yy0Rx7ejid8.left", "localSecond" : "1yy0Rx7ejid8.right" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "1yy0Rx7ejid8.top" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "1yy0Rx7ejid8.bottom.start", "localSecond" : "1yy0Rx7ejid8.left.start" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "1yy0Rx7ejid8.bottom.end", "localSecond" : "1yy0Rx7ejid8.right.start" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "1yy0Rx7ejid8.top.start", "localSecond" : "1yy0Rx7ejid8.left.end" });
                    }
                    {
                        skConstraint(sketch, "1yy0Rx7ejid8.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "1yy0Rx7ejid8.top.end", "localSecond" : "1yy0Rx7ejid8.right.end" });
                    }
                    {
                        skConstraint(sketch, "GUpgZzz48ahi.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "GUpgZzz48ahi.start", "localSecond" : "1yy0Rx7ejid8.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "GUpgZzz48ahi.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "GUpgZzz48ahi", "localSecond" : "1yy0Rx7ejid8.left" });
                    }
                    {
                        var uwaNLyeHdxGGjp_query;
                        uwaNLyeHdxGGjp_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$6NddMnB1nTS9left",id);
                        skConstraint(sketch, "GUpgZzz48ahi.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "GUpgZzz48ahi.end", "externalSecond" : qUnion([uwaNLyeHdxGGjp_query]) });
                    }
                    {
                        skConstraint(sketch, "Brorhe1iNy2E.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "Brorhe1iNy2E.start", "localSecond" : "1yy0Rx7ejid8.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "Brorhe1iNy2E.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "3", "name" : "", "localFirst" : "Brorhe1iNy2E", "localSecond" : "1yy0Rx7ejid8.bottom" });
                    }
                    {
                        var ICtBFJfCIeVmIV_query;
                        ICtBFJfCIeVmIV_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottom",id);
                        skConstraint(sketch, "Brorhe1iNy2E.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "Brorhe1iNy2E.end", "externalSecond" : qUnion([ICtBFJfCIeVmIV_query]) });
                    }
                    {
                        skConstraint(sketch, "Cy5PLHGt3BJX.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "Cy5PLHGt3BJX.start", "localSecond" : "1yy0Rx7ejid8.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "Cy5PLHGt3BJX.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "4", "name" : "", "localFirst" : "Cy5PLHGt3BJX", "localSecond" : "1yy0Rx7ejid8.right" });
                    }
                    {
                        var pEDphTSnRiLJcv_query;
                        pEDphTSnRiLJcv_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$6NddMnB1nTS9right",id);
                        skConstraint(sketch, "Cy5PLHGt3BJX.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "Cy5PLHGt3BJX.end", "externalSecond" : qUnion([pEDphTSnRiLJcv_query]) });
                    }
                    {
                        skConstraint(sketch, "oUpBrcnTvnoV.1", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "Cy5PLHGt3BJX", "localSecond" : "GUpgZzz48ahi" });
                    }
                    {
                        var ycJFfpmnajxtBu_query;
                        ycJFfpmnajxtBu_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$6NddMnB1nTS9left",id);
                        skConstraint(sketch, "p4o7Nhka2ipk", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([ycJFfpmnajxtBu_query]), "localSecond" : "1yy0Rx7ejid8.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -3.1275235276696023, "labelDistance" : 0.009358122478721953 * meter });
                    }
                    {
                        skConstraint(sketch, "NiITRYRYV3Ab", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "Brorhe1iNy2E", "direction" : DimensionDirection.MINIMUM, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.24944159229578164, "labelDistance" : -0.004752045541839979 * meter, "length" : { 'value' : try(11 * millimeter), 'expression' : "11 mm" }.value });
                    }
                    skSetInitialGuess(sketch, initialGuessF0QMITcZoXEqNtx_2);
                    skSolve(sketch);
                }
            };
        try(features.F0QMITcZoXEqNtx_2(id));
        features.FdVoKzHNXWbSP1z_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yTMyOhsUaoMdnn_query;
                    yTMyOhsUaoMdnn_query = qSketchRegion(id + "FS3DCRn3qdfucHn_0", true);
                    var YLfRjaXbMAZqUI_query;
                    YLfRjaXbMAZqUI_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 11" }
                    extrude(context, id + "FdVoKzHNXWbSP1z_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([yTMyOhsUaoMdnn_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try((16 - 9) * millimeter), 'expression' : "(16-9) mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([YLfRjaXbMAZqUI_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FdVoKzHNXWbSP1z_2(id));
        features.FyDnp4gbxBcG9YN_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var fkHjckyOfkYDeO_query;
                    fkHjckyOfkYDeO_query = qSketchRegion(id + "F0QMITcZoXEqNtx_2", true);
                    var mEJPMjGQCHjvgS_query;
                    mEJPMjGQCHjvgS_query=qCompressed(1.0,"&1c4$eJx9UMtuwjAQ/JntsQjnBT0ax4GIJlA7fXCKnNiAW4hD4qiFr28CUi+VOO7O7OzMPMx8eOlUc04CjhyQuhXHQu86YbWpQmEFRonzH8nOteLIhRWL53GKn/OQrmka0pRs+BOYRu90JQ4t9sg48bkAVVltz8PVTAD9G7gHNJxTXsBet9Y0t+UUCKM4i1dpD5haNdeXsZw5EEuMOEKjACLuhoRV7kluu3JR5eNv3ahV3X8/DXGuQhL4kmZkkdM0i7MNV9B+KVvubwZiycte6DNxX0t8qkp97ApjrTkOnpnHfBawCZsywQpWMskfkTNywZr6Du7BQW3tHYIPfTd7yzwS9OEjTOhA4hPQLbeisRGbkuKW8Qki+WaWl0X68V7wNbrkjqnpj206qVgxtITX+aDwC12ukjA=",id);
                    var ftFQyWhCWjAafX_query;
                    ftFQyWhCWjAafX_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 12" }
                    extrude(context, id + "FyDnp4gbxBcG9YN_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([fkHjckyOfkYDeO_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([mEJPMjGQCHjvgS_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : true, "offsetDistance" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([ftFQyWhCWjAafX_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FyDnp4gbxBcG9YN_2(id));
        features.FDX4QDbkqtwrA0x_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFDX4QDbkqtwrA0x_2 = { "KWyGBdomfjnD.bottom" : [-0.0019812506207939114, 0.015, 1.0, 6.123233995736766E-17, -0.015518749379206097, 0.019481250620793922], "KWyGBdomfjnD.top" : [-0.0019812506207939114, 0.012499999999999994, 1.0, 6.123233995736766E-17, -0.0155187493792061, 0.019481250620793922], "KWyGBdomfjnD.left" : [-0.017500000000000005, 0.0062500000000000056, 6.123233995736767E-17, -1.0, -0.008749999999999992, -0.0062499999999999865], "KWyGBdomfjnD.right" : [0.017499999999999998, 0.006249999999999994, 6.123233995736767E-17, -1.0, -0.008750000000000008, -0.006250000000000001], "532VG0GwczmD" : [0.0, 0.0025, 1.1102230246251565E-16, -1.0, -0.009999999999999993, 0.0025] };
                    {
                    }
                    var HxsMHojVHTXpnL_query;
                    HxsMHojVHTXpnL_query=qCompressed(1.0,"&256$eJxlUU1zmzAU/DOvR3sQBgNHPoSLW7AjMWmdCwNIdRQniIBcQ359BWQ6aXOQRtqn3bf79CWw4e7KuzHd0goY78RvzuJOvvgoNFKbGNNOkQlM9OVLJc7XUgnZRKUqfZSanyv52HKKNnAgyS7J/O9FhI84i3AWnqgHshNn0ZTP/SJPS+CNEmqcWEEJ+O+FWoCjHdaeHkWvZLeALoQE+3lyyHRBtrybWyYsMCFhPqIIrbcQXzdvdnejw33S+0oW6CY6fmh199cp6CzEgH7Defi1wFme5CfKob9wVT8uBhJG6/UG9pa3v/npxczfDCVbYoeOthX7ISYOcYkX1ktLD+KnPffczCz9y711zAtTtnhQ3ZVxUuuM9AfW4Ey0CbI+sFfIWTtaoJLymZeNbIPloGkWhIfjaSZo67/0l+S69j44gqbpE5NsiPWO2GT7r60Vh9i4S5O8fpA/8WumhsIkNWGE63QrZAEaR4MMDn8SzP3f2MRHLsRj1LTWuRqCeuedslkAOR8DmJZ+WOlVgzZtQ4rJDv8BH8C7Eg==",id);
                    annotation { "Feature Name" : "Sketch 14" }
                    var sketch = newSketch(context, id + "FDX4QDbkqtwrA0x_2", { "sketchPlane" : qUnion([HxsMHojVHTXpnL_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "KWyGBdomfjnD.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "KWyGBdomfjnD.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "KWyGBdomfjnD.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "KWyGBdomfjnD.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "532VG0GwczmD", { "construction" : false, "index" : "5" });
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "KWyGBdomfjnD.top", "localSecond" : "KWyGBdomfjnD.left" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "KWyGBdomfjnD.bottom", "localSecond" : "KWyGBdomfjnD.top" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "KWyGBdomfjnD.left", "localSecond" : "KWyGBdomfjnD.right" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "KWyGBdomfjnD.top" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "KWyGBdomfjnD.bottom.start", "localSecond" : "KWyGBdomfjnD.left.start" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "KWyGBdomfjnD.bottom.end", "localSecond" : "KWyGBdomfjnD.right.start" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "KWyGBdomfjnD.top.start", "localSecond" : "KWyGBdomfjnD.left.end" });
                    }
                    {
                        skConstraint(sketch, "KWyGBdomfjnD.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "KWyGBdomfjnD.top.end", "localSecond" : "KWyGBdomfjnD.right.end" });
                    }
                    {
                        skConstraint(sketch, "LH6rR9mMbncB", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "KWyGBdomfjnD.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -1.4665578795257515, "labelDistance" : -0.010924631669194646 * meter });
                    }
                    {
                        skConstraint(sketch, "d9BoGb484dzK", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "KWyGBdomfjnD.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(35 * millimeter), 'expression' : "35 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.46798925512215644, "labelDistance" : -0.003921010139149441 * meter });
                    }
                    {
                        var oMOCyPUmFlaPiE_query;
                        oMOCyPUmFlaPiE_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "532VG0GwczmD.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "532VG0GwczmD.end", "externalSecond" : qUnion([oMOCyPUmFlaPiE_query]) });
                    }
                    {
                        skConstraint(sketch, "nTXczSVcfj0s", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "532VG0GwczmD" });
                    }
                    {
                        skConstraint(sketch, "hicNnOPbg9Hn", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "KWyGBdomfjnD.top", "localEntity2" : "532VG0GwczmD.start" });
                    }
                    {
                        var UWIZdddztcTTNu_query;
                        UWIZdddztcTTNu_query=qCompressed(1.0,"&1c4$eJx9UE1zgjAU/DOvxzpGPtRjCEGxBW1Cx/HEBBI1rRKE0NZ/X9CZXjrj8b3dt293nwIP3jrVXBOfowlI3YpzoQ+dsNpUobACo2TyH8muteLIgTWLF3GKX/OQbmga0pTs+BxMow+6EqcWu2SceFyAqqy21+EqEED/Bu4CDReUF3DUrTXNfTkDwijO4nXaA6ZWze1lLIMJxBIjjtDIh4g7IWGVc5H7rlxW+fhbN2pd998vQ5ybkAT+QjOyzGmaxdmOK2g/lS2PdwOx5GUv9JE47yW+VKU+d4Wx1pwHz8xlHvPZlM2YYAUrmeTPaDJywJr6Ae7CSe3tA4IHfTdHy1zi9+EjTOhA4lPQLbeisRGbkeKecQ5R+hOs2q/VdkW3DC1yZGr6Y5tOKlYMLeFNPij8AlQDkdg=",id);
                        var ipqRqiCbOUglKh_query;
                        ipqRqiCbOUglKh_query=qCompressed(1.0,"&299$eJx9Ud1zojAQ/2f2HnUMHyqPAYKFO9FLuDp9YgLEmqoEIVTtX9+g1870bqZvu9n9fW1++C787kV7XbqsgEq08lVUUauO2AomyylDFlSy48dCPvdcS1WHXHOMltb/k+zaCIZsWNF4Eaf4Vx6SNUlDkgZPzAPVymdZ80OHHUPsMg6i1lJfB5TPgXw2zAESLohxs5OdVu39cQ4BJTiLV6kZqEa0N8m48i2IK4wYQuMpRMwOA1rbp2rblw91PjnLVqwao34aIt6IKmA/SRY85CTN4uyJCej2Qpe7u4G4YqUhelnaf0p8qkt57AultToOnqlLp3RG59SjBS1pRQUbIXtsg1bNN3MHDmKrv1lwwdxmp6kbzEz4CAdkWGIzkB3TvNUR9YLyntGDKL34SfeabBKyoWiRI9WQi277StByuBJe5wPDTQ4NH0UtalMHo68GPghHAqLefnPbM7s8xh3WKkd/rZXjEZpC4njJGS/3VvY2MXDE/8GjLUQvifDmqcXx/tFZZ7llnHBgG2LqW5qvqiNrOp6ZJIVSB8Fr1fj3wqA8iNOMUEaC7B1I6dCw",id);
                        skConstraint(sketch, "abnkNAxP1TKP", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "externalFirst" : qUnion([qCoEdge(UWIZdddztcTTNu_query, ipqRqiCbOUglKh_query)]), "localSecond" : "KWyGBdomfjnD.bottom" });
                    }
                    skSetInitialGuess(sketch, initialGuessFDX4QDbkqtwrA0x_2);
                    skSolve(sketch);
                }
            };
        try(features.FDX4QDbkqtwrA0x_2(id));
        features.FxRMNKFMD7nbbO4_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CraLklWaoCLFfd_query;
                    CraLklWaoCLFfd_query = qSketchRegion(id + "FDX4QDbkqtwrA0x_2", true);
                    var QCWeMHyJunsKiI_query;
                    QCWeMHyJunsKiI_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 15" }
                    extrude(context, id + "FxRMNKFMD7nbbO4_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([CraLklWaoCLFfd_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([QCWeMHyJunsKiI_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FxRMNKFMD7nbbO4_2(id));
        features.FN3cAkQohATgKVS_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFN3cAkQohATgKVS_2 = { "s791FIv9fWB2" : [5.911313928663469E-5, 0.00475, 1.0, 5.51091059616309E-16, -0.0028091131392866337, 0.0026908868607133634], "NZV11W0rB1SA" : [0.0, 0.001, 1.110223024625156E-16, -1.0, -0.00375, 0.0010000000000000007], "aws801qrXYJQ.0.startCap" : [-0.002749999999999999, 0.004749999999999998, 1.0, 0.0, 0.00175, 1.0, -4.71238898038469, -1.5707963267948972], "aws801qrXYJQ.0.endCap" : [0.002749999999999998, 0.004749999999999999, 1.0, 0.0, 0.00175, 1.0, -1.5707963267948966, 1.5707963267948972], "aws801qrXYJQ.0.left" : [3.091131392866331E-4, 0.006499999999999997, 1.0, 5.51091059616309E-16, -0.003059113139286633, 0.002440886860713365], "aws801qrXYJQ.0.right" : [-1.9088686071335934E-4, 0.0029999999999999996, 1.0, 5.51091059616309E-16, -0.0025591131392866387, 0.0029408868607133567], "aws801qrXYJQ.01.offset" : [0.0, 0.0, 0.0, 0.0], "aws801qrXYJQ.02.offset" : [0.0, 0.0, 0.0, 0.0], "aws801qrXYJQ.0.t1" : [-1.5707963267948972], "aws801qrXYJQ.0.t2" : [1.5707963267948961], "aws801qrXYJQ.0.t3" : [-1.5707963267948972], "aws801qrXYJQ.0.t4" : [1.5707963267948961], "LpZLyK1ZnJ6S" : [-3.040294182631043, -0.0554728573356623] };
                    {
                    }
                    var YDvEhcnyfDKqrN_query;
                    YDvEhcnyfDKqrN_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 12" }
                    var sketch = newSketch(context, id + "FN3cAkQohATgKVS_2", { "sketchPlane" : qUnion([YDvEhcnyfDKqrN_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "s791FIv9fWB2", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "NZV11W0rB1SA", { "construction" : true, "index" : "2" });
                    skArc(sketch, "aws801qrXYJQ.0.startCap", { "construction" : false, "index" : "1" });
                    skArc(sketch, "aws801qrXYJQ.0.endCap", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "aws801qrXYJQ.0.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "aws801qrXYJQ.0.right", { "construction" : false, "index" : "4" });
                    {
                        skConstraint(sketch, "s791FIv9fWB2.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "s791FIv9fWB2" });
                    }
                    {
                        var iijRchkWbRAcvZ_query;
                        iijRchkWbRAcvZ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F963HRcLm3oc33H_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$520DxAiTAiVO",id);
                        skConstraint(sketch, "LheHdheDhQCr", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([iijRchkWbRAcvZ_query]), "localSecond" : "s791FIv9fWB2", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.75 * millimeter), 'expression' : "4.75 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 2.494581285742997, "labelDistance" : 0.0046699505764991045 * meter });
                    }
                    {
                        skConstraint(sketch, "tv6p34GoVXYj", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "s791FIv9fWB2", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5.5 * millimeter), 'expression' : "5.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.40472563257065325, "labelDistance" : -0.0046379308700561514 * meter });
                    }
                    {
                        skConstraint(sketch, "NZV11W0rB1SA.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "NZV11W0rB1SA.start", "localEntity2" : "s791FIv9fWB2" });
                    }
                    {
                        var OcAGhIymIHrfkY_query;
                        OcAGhIymIHrfkY_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "NZV11W0rB1SA.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "NZV11W0rB1SA.end", "externalSecond" : qUnion([OcAGhIymIHrfkY_query]) });
                    }
                    {
                        skConstraint(sketch, "x615Mx1DLmPz", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "NZV11W0rB1SA" });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.startCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap.center", "localSecond" : "s791FIv9fWB2.start", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.endCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "aws801qrXYJQ.0.endCap.center", "localSecond" : "s791FIv9fWB2.end", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.01.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "1", "name" : "", "localOffset" : "aws801qrXYJQ.0.left", "localMaster" : "s791FIv9fWB2", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.02.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "2", "name" : "", "localOffset" : "aws801qrXYJQ.0.right", "localMaster" : "s791FIv9fWB2", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.c1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap.start", "localSecond" : "aws801qrXYJQ.0.right.start", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.c2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap.end", "localSecond" : "aws801qrXYJQ.0.left.start", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.c3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "aws801qrXYJQ.0.endCap.start", "localSecond" : "aws801qrXYJQ.0.left.end", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.c4", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "aws801qrXYJQ.0.endCap.end", "localSecond" : "aws801qrXYJQ.0.right.end", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.t1", { "constraintType" : ConstraintType.TANGENT, "index" : "1", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap", "localSecond" : "aws801qrXYJQ.0.left", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.t2", { "constraintType" : ConstraintType.TANGENT, "index" : "2", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap", "localSecond" : "aws801qrXYJQ.0.right", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.t3", { "constraintType" : ConstraintType.TANGENT, "index" : "3", "name" : "", "localFirst" : "aws801qrXYJQ.0.endCap", "localSecond" : "aws801qrXYJQ.0.left", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.0.t4", { "constraintType" : ConstraintType.TANGENT, "index" : "4", "name" : "", "localFirst" : "aws801qrXYJQ.0.endCap", "localSecond" : "aws801qrXYJQ.0.right", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "aws801qrXYJQ.diameter", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap", "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "labelRatio" : 4.146453808464668, "labelAngle" : 2.309769672569333 * radian, "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "LpZLyK1ZnJ6S", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "localFirst" : "aws801qrXYJQ.0.startCap", "localSecond" : "aws801qrXYJQ.0.endCap", "direction" : DimensionDirection.MINIMUM, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.534983368291094, "labelDistance" : -0.014843025927623526 * meter, "driven" : true });
                    }
                    skSetInitialGuess(sketch, initialGuessFN3cAkQohATgKVS_2);
                    skSolve(sketch);
                }
            };
        try(features.FN3cAkQohATgKVS_2(id));
        features.FJ9oTwrp1ZknlDK_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CEBIZHksxlcNpp_query;
                    CEBIZHksxlcNpp_query = qSketchRegion(id + "FN3cAkQohATgKVS_2", true);
                    var HRYWrjJURmypiA_query;
                    HRYWrjJURmypiA_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 13" }
                    extrude(context, id + "FJ9oTwrp1ZknlDK_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([CEBIZHksxlcNpp_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([HRYWrjJURmypiA_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FJ9oTwrp1ZknlDK_2(id));
        features.F4zvuNvvb3olS1t_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var peUahjBeTGjSLW_query;
                    peUahjBeTGjSLW_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1yy0Rx7ejid8bottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FyDnp4gbxBcG9YN_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var DfYdixGUHWpyed_query;
                    DfYdixGUHWpyed_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1yy0Rx7ejid8bottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FyDnp4gbxBcG9YN_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "F4zvuNvvb3olS1t_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([peUahjBeTGjSLW_query, DfYdixGUHWpyed_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.F4zvuNvvb3olS1t_2(id));
        features.FOero7AjTl4eqs3_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var rKWtjQIUnKPJRS_query;
                    rKWtjQIUnKPJRS_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1yy0Rx7ejid8topR5R6R7R8S7$isStartFR9CcA1S11.9$FyDnp4gbxBcG9YN_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 7" }
                    chamfer(context, id + "FOero7AjTl4eqs3_2", { "entities" : qUnion([rKWtjQIUnKPJRS_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FOero7AjTl4eqs3_2(id));
        features.F5GAOHfCz7gdpUh_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var iTcHKSoPqIslFJ_query;
                    iTcHKSoPqIslFJ_query=qCompressed(1.0,"&1ec$eJxlkFtzgjAQhf9M+qhjQLw8comIVrQJLfWJgSRqWiEIwaq/vkE67Ux9y+7Z/c7ZPDkWeGl4dV1ZJAOMV+LM2aySuW24A92DBmCiTvNM7JtUCVl4qUptuDIelehacgJNsMaBH4T2c+KhDQo9FLpbMgWyEntRpMf6B5wCXiihru2WkwL0W5AhQJ6PdJqDqJWsuuYEuBjZUbAOtSBLXt0tA+YYIGA2JBD2R2BGTM/FhXliu4bOi2TwJSq+LrX7qT3xDmKALFHkzhMURkG0JRzUn1zRQxcgYIRq0MfKfKX2qaAibzKplMzbzNjCIzzGEzzFGaaYYU560OwPwZHv1J/o0i7PFMzCi7Ooz4t4gWIM/QTKEl1U1TCOqf4AEqNNlLTH3ukQQ+uR0oOaw97k8jYP3+OMbOAtMbQ7nPyb7UHaH2vTTMojTwtZOt1DW1lghbCPvgHMEJ63",id);
                    var mZTQsxEPqwyAHM_query;
                    mZTQsxEPqwyAHM_query=qCompressed(1.0,"&1e9$eJxlj1tzgjAQhf/M9lHHgHh55BIVrWgTWusTA0nUtEoQglV/fYN22pn6ttmTPd85T54DL7UoL3OHZsBFKU+Cj0p1cC2/Y3bIAi6r9JDJbZ1qqfIg1amL5tajEl8KQZENCxKOw8h9TgK8xFGAI39Nh6BKuZV5uq9+jFMQuZb60lx5KeDfB+0CDsbYpNnJSqvyvhyAT7Abh4vICKoQ5Q0Zcs+CkLuIItTuwYjagU9y+8g3NZvkSedLlmJRGPqxqXgz4kBnOPYnCY7iMF5TAdWn0Gx3DxByyto2fMztV+YecyYPtVZFE5g4pEf6ZECGJCOMcCJoC9ntLuzFRv+JPruHGcIoOnvT6jRdTfGKoHGCVIHPuqy5IMy0pyu8jJOm6c0dEeQ8urSQ8eFvanadRO+rjC7RNbEMHQ3+/W0h1u4baKbUXqS5Krz7YFAOzDEZ42+mm51y",id);
                    var hgevJOuYdIPaAY_query;
                    hgevJOuYdIPaAY_query=qCompressed(1.0,"&1ed$eJxlkEtzgjAUhf9MutQxUHwseUREC9qElrpiIEk1rRCEYNVf3yCddqbukntuvnNOHhwLPLe8voQWyQHjtThxNq9lYRvuSM+gAZhosiIXuzZTQpZepjIbhsa9El8qTqAJ1jjwg8h+Sj20QZGHIndLZkDWYifK7ND8gDPASyXUpXvlZAD9XsgjQJ6PdJq9aJSs++EUuBjZcbCOtCArXt8sA+YYIGA2JBAOx2BOTM/FpXlk7y1dlOnoS9R8XWn3Y1fxBmKArFDsLlIUxUG8JRw0n1zRfR8gYIRq0EdovlD7WFJRtLlUShZdZmzhMZ7gKZ7hHFPMMCcDaA4toKvt1Z/q0j7QDMyjs7NsTstkiRIM/RTKCp1V3TKOqf4BkqBNnHZtb3iIoXVPGUDNYa9ydV1Eb0lONvCaGtoeTv/tDiAdTrRpLuWBZ6WsnP6grSwQIuyjb4S1nys=",id);
                    var aeDmeOYLVDEWtY_query;
                    aeDmeOYLVDEWtY_query=qCompressed(1.0,"&1ea$eJxlj1tzgjAQhf/M9lHHQPHyyCUqWtAmtNQnBpJU0ypBCFb99Y3aaWfq22ZP9jvnPHgOPLeiPkUOLYCLWh4EH9dq51p+z+yQBVw2+a6Q6zbXUpVBrnMXRda9kpwqQZENCxJOwth9ygK8xHGAY39FR6BquZZlvm1+wDmIUkt9ulx5OeDfB30EHEywSbORjVb1bTkEn2A3CRexEVQl6qtlyD0LQu4iilC3D2NqBz4p7T1/b9m0zHpfshaLyrjvLxWvIA50jhN/muE4CZMVFdB8Cs02twAhp6xrw0dkvzB3XzK5a7WqLoGJQ/pkQIZkRArCCCeCdpDddcD02ug/1We3NCMYx0dv1hxm6QynBE0ypCp81HXLBWGmPk3xMskuVa94RJBzT+kgw+Gvan6exm9pQZfonFnGHg3//e0g1h0Y00KprchLVXm3wVg5EGEywd9d+53m",id);
                    annotation { "Feature Name" : "Fillet 6" }
                    fillet(context, id + "F5GAOHfCz7gdpUh_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([iTcHKSoPqIslFJ_query, mZTQsxEPqwyAHM_query, hgevJOuYdIPaAY_query, aeDmeOYLVDEWtY_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value });
                }
            };
        try(features.F5GAOHfCz7gdpUh_2(id));
        features.FOMpMsTEuj7gWNN_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var NEGJZmrpnmGneR_query;
                    NEGJZmrpnmGneR_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FS3DCRn3qdfucHn_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$jM3UcAqncimurightR4R5R6R7S7$isStartFR8CbA1S11.9$FdVoKzHNXWbSP1z_2opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FOMpMsTEuj7gWNN_2", { "entities" : qUnion([NEGJZmrpnmGneR_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FOMpMsTEuj7gWNN_2(id));
        features.FG4Jc4IVN1D8ZoW_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var QYxyykuJkZXgPz_query;
                    QYxyykuJkZXgPz_query=qCompressed(1.0,"&303$eJyVUVuTmjAU/jPpow4EEHmMXCxeABPGXfvCBEiVRQmGWHV//QbcbTv2qQ/JnJzkO98l32YW2FyYuK8nJAclE9UvVgaCn1xNdXQIyqqjp7zaX6iseONRSZG+hv/epPeWEd0AMQ7nYYRWmecnfuT5kbsjDuCi2lcNPXZIV4MtQgFrZCXvPWpGgf/7QEzge3NfaTlUneTi0ZwCF/soDeNIXfCWiYEyLGcQhCXSia6PJyDwXs2Nl9dneRVIu2XwWgkWt4r93BscBpWALP3U/Z75URqmO8JAVzNZHB4CwpIUYwMsX+7zWclPP98aT/IWW3iCbTwlNqg6IqmQAXbc4kHrgOCG19EyWHt2k+exmUHe+jcpLiXDRS8cJVnvCOt9bhiqVhon8Sqe71Q5pFCxDsE+FqwN++dLbGDzEdeXgj+0IwaCi/FuiSu5bcMOSZ7puMAlZsqBBRams7iidQ3Td00lf5DYcm0VbYBc/2mQPgXB24I50whSVG/NJM2gEk4BefFVPSAsDOFfsBE0xrZynnN+ZLTh7exRKJgJ3DjZ/Y+LyChQveEHlO6XW9Jzf7rov5Reu6mmn8XrbrHRWFO6tH0W8+Vh4fD0Klr9R90cveUwBz5TjgxtPIITtWygxFqAJKsw/QDYvO3d",id);
                    var ARmtlzJxihlhhD_query;
                    ARmtlzJxihlhhD_query=qCompressed(1.0,"&304$eJyVUFuTmjAU/jPpow4JoPAYuVi8ACaMu/aFiZJVViUYYtH99Q2423bsUx+SOTkn3/ku3yY2WF25vC9HdAsKLsufvAilOHuG7kAEirJh5225vzJVispnimG4RP9OsnvNKTRBQqJpFONF7gdpEPtB7G2oC4Qs92XFTg2GerFNGeCVKtW9Q00YCH4/qAUCfxpoLYeyUUI+mg7wSICzKIn1QNRc9pRRMUEgKjCkEA5HIPRfrZW/PV5UK7Fxy1FbSp7Umv3SGewXFYDOg8z7ngdxFmUbykFz5Gp3eAiICrobmmD+cp9OCnF+e698JWpikxEZE4eOQdlQxaQKievtHrQuCG9kGc/DpT+uttvEypGog5uS14KTXSccp3nniMAuN4J0K0vSZJFMN7rsUyh5g1EXCzH6+/MnMYn1iOtLwR/aAQfh1fywZUtv66jBSuSQ7EhBuHZggZnlzlq8PKLswzjxN0Vsb6yTDbEXPO2BDgjfZ9x1YsTwcW2lWY60bgboS6DrHmEThP6CDZA5HGvjWyFOnFWinjwKDbOAl6Sb/zERmzt8XIkDzvbzNe24P03AoQNY2zgGvMjXzWxlNF3yHquf5Xy5mLkia2UNfxyrkz/vN6Fn0oFpDAdopM8YaLk2oOkiyn4Bu07uYg==",id);
                    annotation { "Feature Name" : "Chamfer 8" }
                    chamfer(context, id + "FG4Jc4IVN1D8ZoW_2", { "entities" : qUnion([QYxyykuJkZXgPz_query, ARmtlzJxihlhhD_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FG4Jc4IVN1D8ZoW_2(id));
        features.F3QMqTuaLT32MuR_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var sRHsWfUJAJNfwP_query;
                    sRHsWfUJAJNfwP_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$J49JwAMk2Tz0bottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var vHScZJIkAdYWvo_query;
                    vHScZJIkAdYWvo_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$J49JwAMk2Tz0bottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var ziEZXrhxJlRXDz_query;
                    ziEZXrhxJlRXDz_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$J49JwAMk2Tz0topC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var qvosstrLAfhTbR_query;
                    qvosstrLAfhTbR_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$J49JwAMk2Tz0topC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "F3QMqTuaLT32MuR_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([sRHsWfUJAJNfwP_query, vHScZJIkAdYWvo_query, ziEZXrhxJlRXDz_query, qvosstrLAfhTbR_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.F3QMqTuaLT32MuR_2(id));
        features.FYPfi5mY3jrLVGU_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFYPfi5mY3jrLVGU_2 = { "2IbHHWXUCwSb" : [-5.97204675039792E-4, -0.0035, 1.0, 1.8369701987210297E-16, -0.00440279532496021, 0.005597204675039794], "QVZdaCH59m5V" : [0.0, -0.001818887465259652, 1.3877787807814457E-16, -1.0, -0.001818887465259652, 0.0016811125347403482], "G1DMNgiZIbKp.0.startCap" : [-0.005000000000000002, -0.003500000000000001, 1.0, -1.8369701987210297E-16, 0.0025, 1.0, -4.712388980384691, -1.5707963267948972], "G1DMNgiZIbKp.0.endCap" : [0.005000000000000002, -0.0034999999999999996, 1.0, 0.0, 0.0025, 1.0, -1.5707963267948963, 1.5707963267948977], "G1DMNgiZIbKp.0.left" : [-5.972046750397912E-4, -0.0010000000000000005, 1.0, 1.8369701987210297E-16, -0.004402795324960212, 0.005597204675039794], "G1DMNgiZIbKp.0.right" : [-5.972046750397907E-4, -0.006, 1.0, 1.8369701987210297E-16, -0.0044027953249602065, 0.00559720467503979], "G1DMNgiZIbKp.01.offset" : [0.0, 0.0, 0.0, 0.0], "G1DMNgiZIbKp.02.offset" : [0.0, 0.0, 0.0, 0.0], "G1DMNgiZIbKp.0.t1" : [-1.5707963267948972], "G1DMNgiZIbKp.0.t2" : [1.5707963267948948], "G1DMNgiZIbKp.0.t3" : [-1.570796326794897], "G1DMNgiZIbKp.0.t4" : [1.5707963267948977] };
                    {
                    }
                    var mQdjuFOClmUfyP_query;
                    mQdjuFOClmUfyP_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$1yy0Rx7ejid8bottomR5C7S4$FACER7R8R9CcA1S11.9$FyDnp4gbxBcG9YN_2opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Sketch 13" }
                    var sketch = newSketch(context, id + "FYPfi5mY3jrLVGU_2", { "sketchPlane" : qUnion([mQdjuFOClmUfyP_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "2IbHHWXUCwSb", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "QVZdaCH59m5V", { "construction" : true, "index" : "2" });
                    skArc(sketch, "G1DMNgiZIbKp.0.startCap", { "construction" : false, "index" : "1" });
                    skArc(sketch, "G1DMNgiZIbKp.0.endCap", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "G1DMNgiZIbKp.0.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "G1DMNgiZIbKp.0.right", { "construction" : false, "index" : "4" });
                    {
                        skConstraint(sketch, "2IbHHWXUCwSb.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "2IbHHWXUCwSb" });
                    }
                    {
                        var pSKpMTfnzEnYTT_query;
                        pSKpMTfnzEnYTT_query=qCompressed(1.0,"&299$eJx9UUtz2jAQ/jPbIwzyA+OjHzJ4UhsiuU3oxWNLApSCZWzR4vz6ytBkpulMblrtfq/dL6ELjxfRDZlLa+Cik78ETzp1Cqxols0psoDLvjrVcn+ptFRNXOkqQJn1f6cYWkGRDWuSLtM8+FrGeIPzGOfRlvqgOrmXTXXsA8cQu7QC0WiphxEVVoDfC+oAjpfYuDnIXqvu/rmAiOCgSNe5aahWdDfJlIcWpDxAFKHpHBJqxxFp7DPfXdiqKWe/ZSfWrVE/jxFvRBzoAy6iVYnzIi22VED/U2h2uBtIOWWG6CWzv7Hg3DB5utRKa3UaPROXzIlHFsQnNWGEE0EnyJ7aoFX7Sd+Bo9jpTwZcMLs5aOJGngmfBBEeh6gHsqe66nRB/IjdM/qQ8O/q4XWVPz/VdINeS0u1+Kq7CxeEjVsKNuXIcJND46GIRWziBOhfA2+EEwHJ7DFLC/ZDPeNzrq+l9dcam06QA2gYZuTqiRfJFwaOqg94tINkiJvW2dfXkC39bT4SmPPSJ7wpbl4+qE6s+dQzSWqljqJqVBveHwblQ5oXmFAcFX8A1STR0Q==",id);
                        skConstraint(sketch, "QVZdaCH59m5V.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "QVZdaCH59m5V.start", "externalEntity2" : qUnion([pSKpMTfnzEnYTT_query]) });
                    }
                    {
                        skConstraint(sketch, "QVZdaCH59m5V.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localEntity1" : "QVZdaCH59m5V.end", "localEntity2" : "2IbHHWXUCwSb" });
                    }
                    {
                        skConstraint(sketch, "Ljw2CJlfuJWO", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "QVZdaCH59m5V" });
                    }
                    {
                        skConstraint(sketch, "nEXY6EwVGl5A", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "2IbHHWXUCwSb", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3244928089909045, "labelDistance" : -0.005085054379669293 * meter });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.startCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.startCap.center", "localSecond" : "2IbHHWXUCwSb.start", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.endCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.endCap.center", "localSecond" : "2IbHHWXUCwSb.end", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.01.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "1", "name" : "", "localOffset" : "G1DMNgiZIbKp.0.left", "localMaster" : "2IbHHWXUCwSb", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.02.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "2", "name" : "", "localOffset" : "G1DMNgiZIbKp.0.right", "localMaster" : "2IbHHWXUCwSb", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.c1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.startCap.start", "localSecond" : "G1DMNgiZIbKp.0.right.start", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.c2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.startCap.end", "localSecond" : "G1DMNgiZIbKp.0.left.start", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.c3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.endCap.start", "localSecond" : "G1DMNgiZIbKp.0.left.end", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.c4", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.endCap.end", "localSecond" : "G1DMNgiZIbKp.0.right.end", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.t1", { "constraintType" : ConstraintType.TANGENT, "index" : "1", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.startCap", "localSecond" : "G1DMNgiZIbKp.0.left", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.t2", { "constraintType" : ConstraintType.TANGENT, "index" : "2", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.startCap", "localSecond" : "G1DMNgiZIbKp.0.right", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.t3", { "constraintType" : ConstraintType.TANGENT, "index" : "3", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.endCap", "localSecond" : "G1DMNgiZIbKp.0.left", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.0.t4", { "constraintType" : ConstraintType.TANGENT, "index" : "4", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.endCap", "localSecond" : "G1DMNgiZIbKp.0.right", "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        skConstraint(sketch, "G1DMNgiZIbKp.diameter", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "G1DMNgiZIbKp.0.startCap", "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "labelRatio" : 3.6780621878632456, "labelAngle" : 2.068551219336017 * radian, "sketchToolType" : SketchToolType.SLOT });
                    }
                    {
                        var rhJhmkSGboyrQq_query;
                        rhJhmkSGboyrQq_query=qCompressed(1.0,"&1c4$eJx9UMtuwjAQ/JntsQjnBT0ax4GIJlA7fXCKnNiAW4hD4qiFr28CUi+VOO7O7OzMPMx8eOlUc04CjhyQuhXHQu86YbWpQmEFRonzH8nOteLIhRWL53GKn/OQrmka0pRs+BOYRu90JQ4t9sg48bkAVVltz8PVTAD9G7gHNJxTXsBet9Y0t+UUCKM4i1dpD5haNdeXsZw5EEuMOEKjACLuhoRV7kluu3JR5eNv3ahV3X8/DXGuQhL4kmZkkdM0i7MNV9B+KVvubwZiycte6DNxX0t8qkp97ApjrTkOnpnHfBawCZsywQpWMskfkTNywZr6Du7BQW3tHYIPfTd7yzwS9OEjTOhA4hPQLbeisRGbkuKW8Qki+WaWl0X68V7wNbrkjqnpj206qVgxtITX+aDwC12ukjA=",id);
                        var AYowSpBLHgPRSe_query;
                        AYowSpBLHgPRSe_query=qCompressed(1.0,"&258$eJx9UdtuozAQ/Znp41Yxl6R5JGAa1EKyY7rdPiGDncRtwASMdtOvryFttNJKffScmXPzzcqHn4PszumclVAeZSOkiDtdBySc2RlxQKie16XaD9wo3UTc8ICkzv9Ifm4lIy5sMLlPsuCxiOiWZhHNwhe2BN2pvWr4sZ+IfcZBNkaZ83i14kCvD+YBje6pdXNQvdHdZXgHIdIgTzaZBXQru0kyESsHEhEQRsjtHGLmRiE27knshmrdFLM/qpOb1qqfxogTkQD2QPNwXdAsT/IXJqF/k6Y6XAwkglWW6DV1n6rg1FSqHkptjK7Rxzku8I4tQPXM8M7EuAyri/ISYvFLP7yvs9/PJduS98LRLf1rukFIrEbvwbb4DPVZcdIYfakYyVgnOuiiF3hIZmM9X3K4xBIrFCjZD+LeumB0+w3uwVHuzDcLPthvOBj0w4XtOQ5COi0Rz6ZBMr+anZArxT85N2mb9jkdXhf75ywbc4YHXu9kZ085rB7th09JPwAaer6E",id);
                        skConstraint(sketch, "59JQ22eevBZ2", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([qCoEdge(rhJhmkSGboyrQq_query, AYowSpBLHgPRSe_query)]), "localSecond" : "G1DMNgiZIbKp.0.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.4805536018684508, "labelDistance" : 0.027350177988409996 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFYPfi5mY3jrLVGU_2);
                    skSolve(sketch);
                }
            };
        try(features.FYPfi5mY3jrLVGU_2(id));
        features.Fmc9CEw0ElhwsXB_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WktimTgPnSvsvN_query;
                    WktimTgPnSvsvN_query = qSketchRegion(id + "FYPfi5mY3jrLVGU_2", true);
                    var aXbOBVdYWUxfCV_query;
                    aXbOBVdYWUxfCV_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 14" }
                    extrude(context, id + "Fmc9CEw0ElhwsXB_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([WktimTgPnSvsvN_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([aXbOBVdYWUxfCV_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fmc9CEw0ElhwsXB_2(id));
        features.FEfu3PcUC5jTchP_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VuGzEzXTeDAaSg_query;
                    VuGzEzXTeDAaSg_query=qCompressed(1.0,"&43d$eJyVk99zojAQx/+Z3KMO4YfII0LwUAFNMlb74gRIlVoJAp7Sv/4C6p3tTW+mD5Bkk+/uZzebHyMDLE68bIIBiUHKy+wXT71SHBwlMLBiq3IcyBFe1+2fQBWkWcUOcbY9sToTuctqZsNA/XeHNgUnUAMR9sd+aM82Lpqj0EWhsyYWEGW2zXL2Vl3dEwZ4Xmd106pGDKA/C6ID5I6RJNxlVS3Kq3EIHIxs6keh3BAFL7uQfjpSgZ/akEDYHwDvpL0b5Zlcln5l12IDz1nJo0JGP7Zpd45SQKaIOj83KKQ+XRMOqj2vk90VwE9J0tfARLcmZzvYq/RdqUWBDceUWJ7tIGziIbac5BrSAt7rhFvDUGX2fqnP6UYVBbrU5SnlOJE5kickjZ3QwFB/UPeg2Telg1iIN85yUYyuEynTgRPN151Aor/IC6Jy71Y4DNvqYxVrWL9ZDDz4iNXjwFMWgU+TZ7FCx7C+bFSc4BRzmV0P6gA2jYIvJn/N0uFnsFYPh8Br3LzQt/FllIytddg5gOZjAqouD8byS4CENkCA8Bh9B9Fd6Qs33h/rc2krnxGnT814lIrDy2vufoV4wUE49QLXzOM40u+IH2P11OQR0wJ+SBEmyKF3TNlbNJpHs2i8ltOuKzNeda/h9gr+lxCOb9g9qPUNILt8Vz/wYji4U/01sdYUf6dUoZbY+4XY2XQ7XZKHUrVtz87VUIHHcrWeLBSepw4rvqrYxBL0XBbweZ+/udMvKqaxjxdL5jOf/gbiUENt",id);
                    var zojxXAyhKqkvVX_query;
                    zojxXAyhKqkvVX_query=qCompressed(1.0,"&43e$eJyVk99zojAQx/+Z3KMO4YfAI0Lw0AKaZGztixMgtVRLEOIp/esvor2zvenN9AGS7GZ3P/tN8mNsgcWBN108IhkoeFP+4kXYiFdfiy2seboaR2qEl/X5T6AOirJlr1m5OTBZiipgknkw1v/10K7mBBogxdEkSry7dYDmKAlQ4q+IC0RTbsqK7dpLesIAr2Qpu3PUmAH0Z0FMgIIJUoTPZStFczE6wMfIo1GaKIeoedOXjIqxDqLCgwTC4QiEB+PNao7ktIxaT4o1PJYNT2tVfX9uu09UADJD1P+5RgmN6Ipw0G65zJ8vAFFB8qEBpqY7PXrxVqdvmhQ1tnxbYYWej7CNHez6+aWkC8KXKXedRGfedmnO6VoXNTrJ5lBwnKseyT1Sxj7QwtC8iR5Ae2irBJkQO84qUY8vExVmAj+dr/oAhf6kDogq31U4DM/qYx0b2LxaLDz6iDXgINQWcUTzR/GA9ok8rXWc4wJz1d0AmgB2nYZPNn8pC+cz2DkeOiDsgqo2N9lpnE/cVdIngPZtA7qpNmbqy4GCtkCM8AR9BzF4MBdBtt3LY+NpnxFn991kXIjXp5cq+ArxhONkFsaBXWVZar4jfqw10PNbTBdECUWYIJ++Y6q7RdN5epdOVmra38qSt/1ruL6C/zWEsyv2ABpDE+z4k7zBxXD0DvXXxM6m7DtKJUbubRfi2aOb2ZLcKAWHDmDH1tHgvnlYTRdaK1kjfVZ/JdnUFfTY1PBxW+2C2ReSGezjyZL5XUR/AyVZQ/I=",id);
                    annotation { "Feature Name" : "Chamfer 9" }
                    chamfer(context, id + "FEfu3PcUC5jTchP_2", { "entities" : qUnion([VuGzEzXTeDAaSg_query, zojxXAyhKqkvVX_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FEfu3PcUC5jTchP_2(id));
        features.F86LbToDKcqhe9K_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var JsLUnKnWfSrRFs_query;
                    JsLUnKnWfSrRFs_query = qSketchRegion(id + "Fq6S5qk2iqWMKyx_2", true);
                    var DUpwhlHUSjKXzO_query;
                    DUpwhlHUSjKXzO_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 16" }
                    extrude(context, id + "F86LbToDKcqhe9K_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([JsLUnKnWfSrRFs_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([DUpwhlHUSjKXzO_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.F86LbToDKcqhe9K_2(id));
        features.FXIXgx34vTiuDK4_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var ZDpWWgbgoUCOWl_query;
                    ZDpWWgbgoUCOWl_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$6NddMnB1nTS9bottomR4C6S4$FACER6R7R8CbA1S11.9$FCZKuya27e2dCdN_1opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 5" }
                    fillet(context, id + "FXIXgx34vTiuDK4_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([ZDpWWgbgoUCOWl_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FXIXgx34vTiuDK4_2(id));
        features.Ft7T3CSoTIyMIxV_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var agZyUXSmZWsWLH_query;
                    agZyUXSmZWsWLH_query=qCompressed(1.0,"&2c7$eJx9UcFy2jAQ/ZntEQbJNuCjMHIwKYZKLiknj2wpQQEsY8tN4OsroM2Q6UwO0ki7+96+t/ttEsCPTjWnRcALkKrRv5WMG3MgOBosAja43BxhkLoVh0K/dMJqU02FFQQt8P+Z7FQrjjxYsuQhScn3fEpXNJ3SNNrwEEyjX3Ql9i1BV2IBqrLani6oiQD68eE+0OkDdZq2urWmuQXHEDFKsmSZuoSpVXNtmcgJhkQSxBHqDyHuvHPQvPH3ddISa3L0phu1rF3348XolUgCf6RZNMtpmiXZhitod8qW25uARPLSEc39cP5GFjucnQeFsdYcWBCNnLKYRJSN2JiFUXnrGkL8OlfhOMWC7Nb+Ksuxqem7bTqpWOls8ifqgldgwJB/h+6hUX/kCApj9kpUpp7cHg7mQ7Rcbdyghgxdps0w85hP/OtmAjb8rKGnIObeNGKVd5TPXTmr8gErmWTKuekhH14X3s+SHKtSH7rPFAypv5U9jPoeWFN/VeDDXj3bryoCcIve2g+vfAS65VY0NrsTjMYQy7V5PM/SX08FX6Fzjp1tt2Wy+jere5M9LByocKcEVxdCkmaUcRplfwCthNxs",id);
                    annotation { "Feature Name" : "Chamfer 11" }
                    chamfer(context, id + "Ft7T3CSoTIyMIxV_2", { "entities" : qUnion([agZyUXSmZWsWLH_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Ft7T3CSoTIyMIxV_2(id));
        features.FtoOMQtmI75mJb6_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YVantVUMXGYfiW_query;
                    YVantVUMXGYfiW_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$J49JwAMk2Tz0topC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var JVWUQETMNyvypF_query;
                    JVWUQETMNyvypF_query=qCompressed(1.0,"&4a2$eJyVlF13ojAQhv9M9lIPQVC4RIgufoAm2bb2xgMkKH4QhLhqf30D2q1tT/ec3gCZYWaeeZPJr74J5kdeXqZdEoN4x3PG2aAUewe6WmNjvMz+Xm3KYmLo6LVHveF1XT8J1AHLqmgfZ6tjJDORe5GMHDjVv3ropeAEdkCI/aEfOJOlh2Yo8FDgLogNRJmtsjzaVdf0JAI8l5m81FH9CKB/C2IA5A2RIlxnlRTl1WgBFyOH+mGgHKLgZVPSZ30d+MyBBMJ2FwyOnRezPJHzg185UizhKSt5WKjqh1qKJhEDZIyo+3uJAurTBeGg2nKZrK8APiNJuwNGhj06OdOtTl80KQrcdS2FNXBchC1s48i9lbTBYDPithXokbN9MGZ0qYsCnWV5ZBwz1SN5RMrYBCplzbvoFrTaPZUgFmLHo1wU/euHCjOAG84WTYBCT9UGUeW7CYf1Wn3cwQY2b5Yu7n3EaqVgoM2nPk2exRM6BPK81DHDHKequxY0AbxcNHzu8U3GrM9gdTxUjV28vDBW8bmfDO1F0CSA1n0Duql+rPMxoKBNMEV4iH6C6D0Zcy/eHuSpdLTPiOPHy7DPxD7d5N53iGc8DcaDqdfL4zg03hA/1mrp7B7TBn5AESbIpW+Y6mzRcBZOwuFCfTanMuNVMw23KfhfQzi5Ybeg0TbAjqfyDhfD3hvUuymuTclPlAo6ibOdi7VDV+MHcqcUbFsgOlWWBg/l02I01yoZldKNiu8kG9mCnsoCPm/znTf+RrJO/HFnyWzi0/drxM+lcCA2ul9hVQWUHjuz5I9rbmiyntUD4a6jfcrLZiD6E3UlLOsBfwWjAWZv",id);
                    var VTPwBoljTbqCaW_query;
                    VTPwBoljTbqCaW_query=qCompressed(1.0,"&2c7$eJx9UVFzojAQ/jN7jzomgshjgOChB9qEac8nJ0BaqUpoiKf21zfoXcfOzfQhmWR3v2+/b/dH4MLDUepL6vICKqnrP7KKtToQHI5Sl436myMMVd2JQ1G/HIWpVRMJIwhK8f+Z/NJKjsawZMksycivTURXNItoFq65D0rXL3Uj9h1BV2IBsjG1ufSoQAD9/HAHaDSjVtO27ozSt+AUQkZJniwzm1Ct1NeWSRVgSCqCOELDCcTH8burT/z8mHTEqA061VouW9v9rTd6JaqAL2ge/tzQLE/yNZfQ7aQptzcBScXLoQNzx5+fSLrD+ftoL58Nc0PP6opJSJnHpswPy1tPH+LXufSnGRZk9+is8g1WLT0bfawkK61J/kRt8Ap0GXLu0APkDT1LUCi1l6JRbXB7WJgD4XK1tmOaMNTPmmE2Zg5xrntx2eSrhoGEOPrtPETF7s2cNBmdN5iVrGLSepnA4ukyCyp1eH5tokIZow5faRiSf6sHGA3HYFT7XcEAWXXf5F2wi96aT7fcg7rjRmgT30lGU4jPLM0WcRp5TVEsnV5zv2Wy+jete5sDLCyosKcEW+dDkuWUcRrmH5ny3AY=",id);
                    var pAjuVKbQQwnMul_query;
                    pAjuVKbQQwnMul_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$J49JwAMk2Tz0topC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var SeoRlPAHUbuTDS_query;
                    SeoRlPAHUbuTDS_query=qCompressed(1.0,"&4a1$eJyVlF13ojAQhv9M9lKPQVC4DBBd/ABMsm3tjQdIVPwgiLhKf30D2q1tT/ec3gB5h5l5ZpLJL9sAs5MoqmmPxiDeiYwLPijkHkGn02hcFOnfq6YUg0Ck1Rb1htd1/aRQAzw9Rvs4XZ2iMpWZG5URglPtq4VVuaCwCwLiDT0fTRYuDrHvYt+ZUwvIIl2lWbQ7XsPTCIisTMuq9rIjgP8tqA6wO8SKcJ0eS1lcRRM4BCPmBb4yyFwUTUqP2xrwOIIUwnYPDE7dF6M408uDd0SlXMBzWoggV9kPdSuaQBzQMWbO7wX2mcfmVIDjVpTJ+grgcZq0u2CkW6Mzmm419tIpZU56jqmwBsjBxCQWiZxbSgsMNiNhmb4Woe2DHrKFJnN8KYsTF4SrGukjVmLjqDpr3Hm3oNnuqwCxlDsRZTK3rx/KTQdOEM4bB4W+VBvElO3WOKLV3SddohPjpvRI/yNWawkGndnUY8mzfMIHv7wsNMKJIEtVXQsaAFZVh1z6YpNy8zNY7Q9VYZWb5foqvtjJ0Jr7TQBo3hegGerHOh4HCtoAU0yG+CeI7pM+c+PtoTwXqPMZcfxYDW0u98tN5n6HeCFTfzyYuv0sjgP9DfFjrpbG7zEt4PkME4od9oapzhYLwmASDOfqszmVqTg203Cbgv8VRJIbdgvqbQOoU74u73gJ7L9RvUtxLSU/aZXfTdB2JteIrcYP9K5V9bGPzkezAw/F03w066hBd6L8u46NLMnORQ6ft9nOHX/TsW78cWNpOPHY+y3iZaVEkOi9r6gqA16eumHyxzE2LFmH9Tw462i/FEUzD/ZE3QiLer5fASzoZeo=",id);
                    var ujcChVxYbajAZd_query;
                    ujcChVxYbajAZd_query=qCompressed(1.0,"&2c7$eJx9UVFzojAQ/jN7jzomgshjgOChB9qEac8nJ0BaqUpoiKf21zfoXcfOzfQhmWR3v2+/b/dH4MLDUepL6vICKqnrP7KKtToQHI5Sl436myMMVd2JQ1G/HIWpVRMJIwhK8f+Z/NJKjsawZMksycivTURXNItoFq65D0rXL3Uj9h1BV2IBsjG1ufSoQAD9/HAHaDSjVtO27ozSt+AUQkZJniwzm1Ct1NeWSRVgSCqCOELDCcTH8burT/z8mHTEqA061VouW9v9rTd6JaqAL2ge/tzQLE/yNZfQ7aQptzcBScXLoQtzx5+fSLrD+fvI6t4a5oaeFRaTkDKPTZkflremPsSvc+lPMyzI7tFZ5RusWno2+lhJVlqX/Ina4BXoMuTcoQfIG3qWoFBqL0Wj2uD2sDAHwuVqbec0YagfNsNszBziXBfjsslXDQMJcfTbeYiK3Zs5aTI6bzArWcWkNTOBxdNlFlTq8PzaRIUyRh2+0jAk/1YPMBqOwaj2uwIH9vLZfFcxQA58muUe1B03Qpv4TjGaQnxmabaI08hrimLp9JL7LZPVv2HduxxgYUGFPSXYOh+SLKeM0zD/AON13AY=",id);
                    annotation { "Feature Name" : "Fillet 9" }
                    fillet(context, id + "FtoOMQtmI75mJb6_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([YVantVUMXGYfiW_query, JVWUQETMNyvypF_query, VTPwBoljTbqCaW_query, pAjuVKbQQwnMul_query, SeoRlPAHUbuTDS_query, ujcChVxYbajAZd_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FtoOMQtmI75mJb6_2(id));
        features.FPIiAEMoJvPjQ1U_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var TaWSdqegcauhtm_query;
                    TaWSdqegcauhtm_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$J49JwAMk2Tz0bottomC0M5R5R6R7R8R9RbRcRdReS-13.5$rightR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var BpnfFNfGAqgpTT_query;
                    BpnfFNfGAqgpTT_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fu3z5rwSxVIsAto_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$J49JwAMk2Tz0bottomC0M5R5R6R7R8R9RbRcRdReS-13.4$leftR5R6R7R8R9CcA1S11.9$FjJe98N2aAkV4PT_2opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 7" }
                    fillet(context, id + "FPIiAEMoJvPjQ1U_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([TaWSdqegcauhtm_query, BpnfFNfGAqgpTT_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value });
                }
            };
        try(features.FPIiAEMoJvPjQ1U_2(id));
        features.FnDUqXmdOGzEc9F_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var CqoXqyLBZkhHXN_query;
                    CqoXqyLBZkhHXN_query=qCompressed(1.0,"&4a1$eJyVlFt3ojAQx79M9lEP4aLwyCW6qIAm2bb2xQMkKl4IIq7ST9+Admvb0z2nL0D+w8z8ZpLJL8cAsxMv66BHEpDseM44G5Rib0NXaTXGy+zvVZOKgaGtNhb5htd18yRQBSw7xvskW53iKhO5F1exDQP1q4XWBSdQAxH2h35oTxYemqLQQ6E7JxYQZbbK8nh3vIYnMeB5lVV14+XEAP1bEB0gb4gk4To7VqK8iiZwMbKpH4XSIApetil95qjAZzYkEHZ7YHDSXozyTC4P/tGuxAKes5JHhcx+aFrRBmKAjBF1fy9QSH06Jxwct7xK11cAn5G0q4GRbo3OdrBV6YtSiQL3XFNiDWwXYRNbOHZvKS0w2Iy4ZYZqbG8f9CldqKJAl6o8MY6ZrJE8Iim2jrKzxp13B5rdvgyQCLHjcS4K5/oh3XTgRtN56yDRl3KDqLTdGofVpvtYwzo2bkoP9z9idZZgoMwCn6bP4gkdwuqyUDHDHC9ldR1oAFjXCr70+SZj5mewxh/KwmovL/RVcnHSoTUP2wDQvC9ANeSPTTwGJLQBAoSH6CeI3pM+85LtoTqXtvIZcfxYDx0m9stN7n2HeMFBOB4EXj9Pkkh/Q/yYq6Oye0wL+CFFmCCXvmHKs0WjaTSJhnP52Z7KjB/babhNwf8KwukNuwP1rgHkKV9Xd7wY9t+o3qWkkdKftCrUUns7E2ubrsYP5K5VzbGPz0dTgYfyaT6aKXLQ3bj4rmMjS9BzWcDnbb7zxt90TEs+biyZTnz6fov4eSVsiFX+FVVmQMuTNk3/uMaGputpMw/uOt4vednOgzORN8Kime9XN8xmFw==",id);
                    var SOevtUWWdxqLED_query;
                    SOevtUWWdxqLED_query=qCompressed(1.0,"&53f$eJyVlFt3ojAQx79M9lEP4aLwiBBdvAAm2bb2xcMlKl4IQly1n34Daqvtac/ZF0gmmclv/snMr54BpgdWnicdEoN4y/KUpf2S72zoKI0tZWX292KTFgNDW61X5B9e5vWXQBWkWRXt4mx5iETGczcSkQ0n6tcVei4YgRoIsDfwfHs8d1GIfBf5zoxYgJfZMsujbXUJTyLAcpGJc+3ViwB6nxAdIHeAJOEqqwQvL0YTOBjZ1At8ucALVjZHemlPBV5qQwJhuwP6B+3NKI/k9ORVtuBzeMxKFhTy9H0tRRMoBWSEqPN7jnzq0RlhoNowkawuAF5KkrYGhro1PNqTjUrfFMEL3HFMidW3HYRNbOHIuR5pgf56yCzTVyN786SHdK7yAp1EeUgZTmWO5BlJY+MolTXuvFvQbHdlgJjzLYtyXvQuA+mmAycIZ42DRF/IC6Jy7SocVmv1sYZ1bFwtHdx9xGotQF+ZTjyavPIXtPfFaa7iFDO8kNm1oAHg+azgU5ets9T8DFb7Q5nY2c0LfRmfesnAmvlNAGjeJ6AacmMdLwUS2gAThAfofxDdF33qxpu9OJa28hlx9Hwe9FK+W6xz9zvEE574o/7E7eZxHOg3xMezWmp6j2kBz6cIE+TQG6Z8WzQIg3EwmMlh8yozVjXVcK2CnxLCyRW7BfW2AeQrX4k7Xgy7N6oPU1ybkv+RytcSezPlK5suR0/kTqr62UfHylTgvnyZDaeKLHQnKr5TbGhxeiwL+LrJt+7oG8W0+PFiSTj26EcX8XLBL13kgV7/pIum3IRRYwkZcyH4DmvqT9t0sGUL8dOOlqaB9+RIF2QVEVEp+vU+qXTdJ+zwVnDdL9WKFgctTP44xpomq7CuVmcV7RasbKq1N5b9al53n38fR5MH",id);
                    var BBDmmGTNajApAe_query;
                    BBDmmGTNajApAe_query=qCompressed(1.0,"&541$eJyVlFt3ojAQx79M9lEP4aLwiBBdvAAm2bb2xcMlKl4IQly1n34D6lbb057TFwgzmclv/mTmV88A0wMrz5MOiUG8ZXnK0n7JdzZ0lMaWsjL7e7FJi4GhrdYe+YaX7/pJoArSrIp2cbY8RCLjuRuJyIYT9bOHngtGoAYC7A083x7PXRQi30W+MyMW4GW2zPJoW13SkwiwXGTiXEf1IoD+fxAdIHeAJOEqqwQvL0YTOBjZ1At86eAFK5sjvbSnAi+1IYGw3QH9g/ZmlEdyevIqW/A5PGYlCwp5+r6WokmUAjJC1Pk9Rz716IwwUG2YSFYXAC8lSVsDQ90aHu3JRqVviuAF7jimxOrbDsImtnDkXI+0QH89ZJbpq5G9edJDOld5gU6iPKQMp7JG8oyksQmUyhp30S1otrsyQcz5lkU5L3qXhQzTgROEsyZAoi/kD6LSdxUOq7X6WMM6Nq6WDu4+YrUWoK9MJx5NXvkL2vviNFdxihleyOpa0ADwfFbwqcvWWWp+BKvjoSzs7OaFvoxPvWRgzfwmATTvC1ANubHOlwIJbYAJwgP0E0T3RZ+68WYvjqWtfEQcPZ8HvZTvFuvc/QrxhCf+qD9xu3kcB/oN8fGslpreY1rA8ynCBDn0hinvFg3CYBwMZnLZ3MqMVU03XLvgu4JwcsVuQb2tgy1biDtcDLs3qHdTXJuSnyjla4m9mfKVTZejJ3KnFGybIDpWpgL35ctsOFUqEZXCiYqvJBtanB7LAr5u8q07+kIyLX78syQce/R9jHi54Jcx8sCvfxBGU27KqLFszpgLwXdYU7/b1tI08J3fAHKMrN4VJl2QVaSuuV9vlWLXk8IOby3X/dSvaHHQwuSPY6xpsgrrfnVW0W7ByqZfe2M5seb1/PkHckmUAA==",id);
                    var TdwkXYVgWPUTiB_query;
                    TdwkXYVgWPUTiB_query=qCompressed(1.0,"&4a2$eJyVlF13ojAQhv9M9lIPQVC4RIgufoAm2bb2xgMkKH4QhLhqf30D2q1tT/ec3gCZYWaeeZPJr74J5kdeXqZdEoN4x3PG2aAUewe6WmNjvMz+Xm3KYmLo6LVHveF1XT8J1AHLqmgfZ6tjJDORe5GMHDjVv3ropeAEdkCI/aEfOJOlh2Yo8FDgLogNRJmtsjzaVdf0JAI8l5m81FH9CKB/C2IA5A2RIlxnlRTl1WgBFyOH+mGgHKLgZVPSZ30d+MyBBMJ2FwyOnRezPJHzg185UizhKSt5WKjqh1qKJhEDZIyo+3uJAurTBeGg2nKZrK8APiNJuwNGhj06OdOtTl80KQrcdS2FNXBchC1s48i9lbTBYDPithXokbN9MGZ0qYsCnWV5ZBwz1SN5RMrYBCplzbvoFrTaPZUgFmLHo1wU/euHCjOAG84WTYBCT9UGUeW7CYf1Wn3cwQY2b5Yu7n3EaqVgoM2nPk2exRM6BPK81DHDHKequxY0AbxcNHzu8U3GrM9gdTxUjV28vDBW8bmfDO1F0CSA1n0Duql+rPMxoKBNMEV4iH6C6D0Zcy/eHuSpdLTPiOPHy7DPxD7d5N53iGc8DcaDqdfL4zg03hA/1mrp7B7TBn5AESbIpW+Y6mzRcBZOwuFCfTanMuNVMw23KfhfQzi5Ybeg0TbAjqfyDhfD3hvUuymuTclPlAo6ibOdi7VDV+MHcqcUbFsgOlWWBg/l02I01yoZldKNiu8kG9mCnsoCPm/znTf+RrJO/HFnyWzi0/drxM+lcCDW+VdYVQGlx84s+eOaG5qsZ/VAuOton/KyGYj+RF0Jy3rAXwGt5Wac",id);
                    annotation { "Feature Name" : "Fillet 8" }
                    fillet(context, id + "FnDUqXmdOGzEc9F_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([CqoXqyLBZkhHXN_query, SOevtUWWdxqLED_query, BBDmmGTNajApAe_query, TdwkXYVgWPUTiB_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.FnDUqXmdOGzEc9F_2(id));
        features.FecwoI955alMmYW_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var EhWdKVtmqAvDFF_query;
                    EhWdKVtmqAvDFF_query=qCompressed(1.0,"&2c7$eJx9UcFy2jAQ/ZntEQbJNuCjMHIwKYZKLiknj2wpQQEsY8tN4OsroM2Q6UwO0ki7+96+t/ttEsCPTjWnRcALkKrRv5WMG3MgOBosAja43BxhkLoVh0K/dMJqU02FFQQt8P+Z7FQrjjxYsuQhScn3fEpXNJ3SNNrwEEyjX3Ql9i1BV2IBqrLani6oiQD68eE+0OkDdZq2urWmuQXHEDFKsmSZuoSpVXNtmcgJhkQSxBHqDyHuvHPQvPH3ddISa3L0phu1rF3348XolUgCf6RZNMtpmiXZhitod8qW25uARPKy78PcD+dvZLHD2XmwV8+WBdHI6YpJRNmIjVkYlbeeIcSvcxWOUyzIbu2vshybmr7bppOKlc4kf6IueAUGDPl36B4a9UeOoDBmr0Rl6snt4WA+RMvVxo1pyNBl1gwzj/nEv+4lYMPPGnoKYu5NI1Z5R/nclbMqH7CSSaaclyG8LryfJTlWpT50hbHWHD7TMKT+Vvcw6ntgTf1VQQ85dV/kA3CL3toPt3wEuuVWNDa7k4zGEMu1eTzP0l9PBV+hc46dcbdlsvo3rXubPSwcqHCnBFcXQpJmlHEaZX8AoHfcbA==",id);
                    var hdvkEOgyYNZsWR_query;
                    hdvkEOgyYNZsWR_query=qCompressed(1.0,"&2c7$eJx9UcFy2jAQ/ZntEQbJNuCjMHIwKYZKLiknj2wpQQEsY8tN4OsroM2Q6UwO0ki7+96+t/ttEsCPTjWnRcALkKrRv5WMG3MgOBosAja43BxhkLoVh0K/dMJqU02FFQQt8P+Z7FQrjjxYsuQhScn3fEpXNJ3SNNrwEEyjX3Ql9i1BV2IBqrLani6oiQD68eE+0OkDdZq2urWmuQXHEDFKsmSZuoSpVXNtmcgJhkQSxBHqDyHuvHPQvPH3ddISa3L0phu1rF3348XolUgCf6RZNMtpmiXZhitod8qW25uARPKyH8DcD+dvZLHD2XngdG8tC6KRExaTiLIRG7MwKm9NQ4hf5yocp1iQ3dpfZTk2NX23TScVK51L/kRd8AoMGPLv0D006o8cQWHMXonK1JPbw8F8iJarjZvTkKHLsBlmHvOJf11MwIafNfQUxNybRqzyjvK5K2dVPmAlk0w5M0N4XXg/S3KsSn3oCmOtOXymYUj9re5h1PfAmvqrAh/26tl+VdFDPnyY5SPQLbeisdmdYjSGWK7N43mW/noq+Aqdc+x8uy2T1b9h3bvsYeFAhTsluLoQkjSjjNMo+wPqEtxs",id);
                    annotation { "Feature Name" : "Chamfer 12" }
                    chamfer(context, id + "FecwoI955alMmYW_2", { "entities" : qUnion([EhWdKVtmqAvDFF_query, hdvkEOgyYNZsWR_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FecwoI955alMmYW_2(id));
        features.Fgprj1NNHXiI63g_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ouhQwbmLcuxCmP_query;
                    ouhQwbmLcuxCmP_query=qCompressed(1.0,"&313$eJx9UttymzAQ/Zntoz0W4NsjF2EzibEj0SbuCyOQbCslCGPhGn99BU6aNpnJm7S7Z/ecs/vNG8NDI+p2NaEZZIUoueBhrV5c5I9WYxPjopbnW6yPIAu4PLGXTO4bpqUqA6aZi1bW50zSVoIiG9YkWkSxe58GeIPjAMf+ls5B1XIvS1acXKtvzECUWuq2Q3kM8N8PdQAHC2y4HORJq/oWnIFPsJtE69gkVCXqfmTEPQsi7iKK0HAC4ehhFSX5T/WEj7G+pNZvWYt1ZaYfO9F9Iw70Dif+MsVxEiVbKuD0S+j8cCMQcZqbRqhtR+QyFc+SzzKl9c0MMiFTMiNzwkhOOBFkRwfIGTpQiJ1+T/qvfOYQtkFZOfvs4uWL+TZOLVXhi64bLgg3BtBHvEnSTuwH8ADNh1ODz5QqBCtV5d0eBuWAv95s35cXlVr1y5sQq1sLsYlDxq7zP983SoMdhNQOfFLaR75r8mWZjl6V5MMBGsPzyv6eu8cyly/NB8mW9abZcoY2aFV9VTBAU/gqPwZzDwfjmj8zmkLXx10VnYI8Uc1qnfxDGjEI+Q91d13GT48Z3aBralp1J+Fu0h76SegMQud6buLzObNVQZHuvA9lUQjdW+/dm8vsrf8DuNj4lw==",id);
                    annotation { "Feature Name" : "Chamfer 13" }
                    chamfer(context, id + "Fgprj1NNHXiI63g_2", { "entities" : qUnion([ouhQwbmLcuxCmP_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fgprj1NNHXiI63g_2(id));
        features.Fw9uHQGBXWYfX57_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xAfjpngRqlxJeM_query;
                    xAfjpngRqlxJeM_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$1yy0Rx7ejid8rightR5R6R7R8S7$isStartFR9CcA1S11.9$FyDnp4gbxBcG9YN_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var NhWRgbDvYLsPnI_query;
                    NhWRgbDvYLsPnI_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$1yy0Rx7ejid8leftR5R6R7R8S7$isStartFR9CcA1S11.9$FyDnp4gbxBcG9YN_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 14" }
                    chamfer(context, id + "Fw9uHQGBXWYfX57_2", { "entities" : qUnion([xAfjpngRqlxJeM_query, NhWRgbDvYLsPnI_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fw9uHQGBXWYfX57_2(id));
        features.F8eQoe70yWQdTrk_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var GyKoKHgvzHjCFx_query;
                    GyKoKHgvzHjCFx_query=qCompressed(1.0,"&258$eJx9UdtuozAQ/Znp41Yxl6R5JGAa1EKyY7rdPiGDncRtwASMdtOvryFttNJKffScmXPzzcqHn4PszumclVAeZSOkiDtdBySc2RlxQKie16XaD9wo3UTc8ICkzv9Ifm4lIy5sMLlPsuCxiOiWZhHNwhe2BN2pvWr4sZ+IfcZBNkaZ83i14kCvD+YBje6pdXNQvdHdZXgHIdIgTzaZBXQru0kyESsHEhEQRsjtHGLmRiE27knshmrdFLM/qpOb1qqfxogTkQD2QPNwXdAsT/IXJqF/k6Y6XAwkglWW6DV1n6rg1FSqHkptjK7Rxzku8I4tQPXM8M7EuAyri/ISYvFLP7yvs9/PJduS98LRLf1rukFIrEbvwbb4DPVZcdIYfakYyVgnOuiiF3hIZmM9X3K4xBIrFCjZD+LeumB0+w3uwVHuzDcLPthvOBj0w4XtOQ5COi0Rz6ZBMr+anZArxT85N2mb9jkdXhf75ywbc4YHXu9kZ085rB7th09JPwAaer6E",id);
                    var wawxgmFQDTKHQE_query;
                    wawxgmFQDTKHQE_query=qCompressed(1.0,"&4d4$eJx9U1ubmjAU/DPpo34miJdHxIDsKtgE17UvfECCZqvAQuxefn1DsEp3t30CTjgzc+ZMvs1M8P3Mq7fViCaA8Ur84sypipM90JXkyHPWViyoaxABJur4lIj9OZaiyOexjC24Qp9PwreSU2iAgHiu51vLaI7X2J9j397RKSgqsRd5fKw1sEljwHMp5FvTNYsBvn7QIcBzFys1B1HLomqLE2ATbIVe4KuDouSVpvTYDAGPWZBC2B8Bhxpzm+TGM8vO6SKPBi+i4kGp2J+boTUQA/Qeh/Yiwn7ohTvKQf2Ty/TQCvAYTRXQ08rYpNZznorTOSmkLE5kRMZkQqZ0DERNZVxJh8T2hXkKHPZQ3L8v/MdtQtfwPUJFiV9ldWacsEa7tY4uQ10s9nJZtE6QgYX0ExE4JCN7ogxwLBs3bDeKHlQk/uvsrv51t73DWwLdCCrsGNAtXodR09FBITBt+wkcE0Zg1ilpyB6c9MdKeFIURx7nRTlrXxSkCVaYuPjPxH+NGazKVR3i89N4v/X9Zkz7EJ8yXmkps6Xatx6UoCYjxFCzh8E6WAbuTr3qjQteW0Yrtf2HDIlpKdmtG1dWkirhnGRK6rBvAhWfg/w4hRI1AY7pWsEis9/He1ZuDo0oRxyPXHY03eyx0JVz+H9OA0g13r/Ph+DIM0lQpgAH7XUh8NNODdRph7yzssanL39qNmawTgUNVQWZBCYXGuUcMdKbG9B0Lo2XsOkA3QAMDaCeNAMh2eDO1exmBU0bZvPTcj64dM1kBpzdOhPmaWc8VcsHdxOhiz9pv7mPLpyv/L344SX35UDF3o7LLzaoo31KpzZ+GeDj4aV+nGkcHdouZc/g/R5SDQgBnVO6XnrhbxZ5ddg=",id);
                    annotation { "Feature Name" : "Fillet 10" }
                    fillet(context, id + "F8eQoe70yWQdTrk_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([GyKoKHgvzHjCFx_query, wawxgmFQDTKHQE_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.F8eQoe70yWQdTrk_2(id));
        features.FzkKEIeRk1ZRfq5_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var rOcYLnmxogvUke_query;
                    rOcYLnmxogvUke_query=qCompressed(1.0,"&23a$eJxlkEFzmzAUhP+MeozHAhOHIwjhMDHYkZSm7oUBJBu5BmEh4vjfR8BMZ9rcpPdm9327P0IPvA5C31OPloALLT8Ej7VqAgct7Qw6gMu+aEp5GgojVRsVpghg6nzfsHsnKHTBjiSbJAu2eYT3OItwhg7UB0rLk2yLSx/AybgAojXS3EdVWAD890NXAEcbbGlq2Rul5+ETQAQHLNlldqE6oaeTCQ8dkPAAUggXjyCmboRI6175caie23x5k1rsOnv9OkacjDigL5ih5xxnLGEHKkD/R5iqngESTitrdE7dtyq4tpVshlIZoxriobUliwOEyZo8ER9V81UfxLu0S3uGh/P69J5luaM6VBfNUWhS2Zjh1paQj8IxN4FjecQhLlnNTRCPPP5r+SBAfNgfpdcc3LPe/ty85Q6pCCfCwsGFBzYwSrOT/J2UL93S9lobawJX38Caykf4tsSX+tb/Ckcw/Gn0wMUERt/xnk1g/yE8OHCxtvpSqYsoWtWF88OqfJBkDBOKEfsCbqC2jA==",id);
                    annotation { "Feature Name" : "Chamfer 15" }
                    chamfer(context, id + "FzkKEIeRk1ZRfq5_2", { "entities" : qUnion([rOcYLnmxogvUke_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FzkKEIeRk1ZRfq5_2(id));
        features.FoFIsVSPNyMLmec_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BKTDTMCaypPONC_query;
                    BKTDTMCaypPONC_query=qCompressed(1.0,"&45f$eJx9U11zojAU/TPZxzomgOgjYKBMFWzCbqUvDh9B00VCIX7tr98A2jrtTB+YSW5yzzn35PDLNsDzgTWX5YSmIC1ZlbPcbcTegs64r+Ws4cehpioGGeoQgZy3yT7l20MiuajmiUwsuETfT6JLzSjUQEh8zw+sxWaOVziY48CJ6QyIhm95lZRtT2jQBLBKcnnpuuwE4I8N1QGee1gp2vFWimYoToFDsBX5YaAORM2antLPbQT83IIUwtEEuOPnpR9lr2KN3wN53qATb1hYK/b3bvQeKAf0CUfO4wYHkR/FlIH2L5PZbhDg5zRTQPByGZOzyd54Pk2FlGJPJsQkUzKjJuAtlUkjXZI4V+YZcC/zqta36dnOvFkcbJCo8Vk2h5yRvNNurTbdUDeUa+sDnI5M1Z0KUbKkErU9LFSPDpxwFRPUWU00BRGFq3ARerFa9sZx1lqof6jrHaITw0IE9vZ+EpGM5ISRQpHpIx2UrJBk4kwVgWs5+E6MmmMKXP3f8RAcj6kmSgplN4fLy5JJJSkB9kK956br+0b8hfWG+FAAN14V3NjH2luz+OP93qCrnmzUEXpwvgy2/NVPn+px2/nqJLXCQcYXIKhM3mczB5/GuNyd2rXdISlR9AWvol7UV3dRodoy9eVA3TQAXS386DP9fiXFkH4Cr/qH3f1c+s+GakCKmqCfrhhAJX8nP2eChooOgeZHMq7abyMTmKp2mPUlld1C/ZGRCsb1z/nJdoLSGzNKRw9IDa+Z4B5b6+zXtNtu1huzxORbNodYn2aHx2fPXr/Exdowuzg4u2RfsOYuD12w/wMaNVXH",id);
                    var SdmDbmcDOzbyVd_query;
                    SdmDbmcDOzbyVd_query=qCompressed(1.0,"&38b$eJxlUkt3oyAY/TPMsjnBaB5LNWg9TdSCM43deFAwoWPEKnnNrx806TTTLvTghfv4rvxwLPB84O1lPSU5yCteM868Vu5t6I4HjPFWHK+YRix8xaEBmOjoPhfbA1VC1kuqqA3Xxved5NJwAicgwoEfhPYqW6IYhUsUuilZANmKrahp1Q2GFqGA10qoS89yKED/PogJ0NJHOtFOdEq2V3AOXIzsJIhCvSEb3g6WAXMMEDAbEghHU+CNn9dBUrzKDXoP1TkzTqLlUaPd3/vRByEGyBNK3McMhUmQpISD7jdXxe4aIGCk0ELwchnj84y/CTbPpVJyj6d4hud4QWZAdETRVnmYujfnBfAuy7oxt/nZKfxFGmaGbNBZtQfGMeuz23HWD/WhcqM+wPloptm5lBWntWyc60JzTOBGcYqNvmo80RJJFEeryE/1cihO8M42hh91O4NNbNkGhkO9n0a4wAxzXGozc2SCipcKT925NvBsF92F0XPMgWf+OR7C4zGfyIpA1c/hiariSkeiwFnp/5n1vG/GX1w/FB9K4KVxKax9OnlrV7/8n5lxy1OMekMfLtfhVrwG+VMz7vpeXdpoHcP6IgR1yfti4aLTGFW7U7dxeiUdirygOBlCfW3XKDWt0A8D+qQFSLwKks/bH9RK3nJf37o8884aw5mOOpn8B+UagsX3QXW60+Lw+Ow7m5e03Fizvjp3R/clb++66y/BX7PBGoE=",id);
                    var AaRvfpgKiBpTpA_query;
                    AaRvfpgKiBpTpA_query=qCompressed(1.0,"&45d$eJx9U9tuozAU/BnvY6PYQBIegRiKmkBq2G3oC+JiEncJpuDc9uvXXNJGrdQHJPvYZ2bOePhlauD5SJvrehakIC1pldPcbvjBgNa0r+W0YaehJisaGeoQgZy1ySFlu2MiGK+WiUgMuEbfT8JrTQOoAJ+4jusZq3iJN9hbYs+KAh3whu1YlZRtT6gFCaCVYOLadZkJwB+bQAV46WCpaM9awZuhuAAWwUbo+p484DVteko3NxFwcwMGEE5mwJ4+r90we+Vb/O6JS4zOrKF+Ldnfu9F7oBwETzi0HmPshW4YBRS0f6nI9oMANw8yCQSv1ym5zOkbyxcpF4IfyIzMyYLowRywNhBJI2ySWCOzDuzrsqrVXXoxM0ePvBjxGl9Ec8wpyTvtxibuhrqhjK0PcDGZy+6U85ImFa/NYSF7VGD5m4igzmqiSIjQ3/gr34nksjeO0dZA/UONd4hKNAMR2Nv7SUQykhNKCkmmTjQgX2EvyMxaSAbbsPCdGjnIAtjqv9PRO51ShZcBFN0gNitLKqSmBJgr+aBx1/eN+QvtDfGhAHa0KZh2iJS3ZvXH+R2jUVA26d7Mgcu1t2OvbvpUT2UqraSWKEj7AgOlx4dMt/B5isv9ud2aHY6UFLzgTdhL+mouKmRbJr8cyJsaCDYrN/wMv1sJPoSfwFH9sLufSv3ZTwUIXv9wroKSFoIg+DkS1GRwCJx/5GKUfpuYwFQCwKwvyeQW8n8MZSzG/+YnzwlKb9wonTwgOTtC4B5b6bxXlNtO731ZY/ItmUOoz/rx8dkxty9RsdXmXRasfXIoaHMXhi7W/wH/TFTI",id);
                    var DBALHDgSubzYKk_query;
                    DBALHDgSubzYKk_query=qCompressed(1.0,"&38a$eJxlUl13ojAU/DPZx3oMgh+PgIFyqkATdit94QQSNV0kFOLX/voNaLeuPsBJJrkzc+fmh2OB1z1vzssxyUFe8opx5jVyZ0N32GOMN+JwwTRi4QsODcBES3e52OypErKaU0VtuDQeT5JzzQkcgQgHfhDai2yOYhTOUeimZAZkIzaiomXbC1qEAl4poc5dlUMB+rchJkBzH2lHW9Eq2VzAKXAxspMgCvWBrHnTSwbMMUDAbEggHIyBN3xdBknxLlfoM1SnzDiKhke1Vv/sWu+JGCAvKHGfMxQmQZISDtrfXBXbi4GAkUITwfN5iE8T/iHYNJdKyR0e4wme4hmZANESRRvlYepelWfAO8+r2tzkJ6fwZ2mYGbJGJ9XsGces827HWdfUF8u19AlOBxNdnUtZclrJ2rksdI0J3ChOsdFFjUeaIoniaBH5qV72wQne2kY/qOsdbGLLNjDs4/0WwgVmmOO1FjMHFtBT2Co8dqdawbNddONGNzIFnvnnsA8Ph3wkSwJV14gnypIr7YkCZ6EHmnV1D8p3sl+MT2vgpfFaWLt09NEsfvk/M+NqqBh0M/PhfBluxHuQv9RD/SpdWmsWw7qjgTrjXTFz0XGIyu2xXTkdj7ZE3lCc9JbuwzXWuqzQHwP6pgVIvAiS78cfVEpeXV/+OjvzRhrDiTY6Gv0H5RqCxWOb2t1xtn9+9Z3VW7peWZMuOHdLd2ve3CTXvYG/fjwZ/A==",id);
                    annotation { "Feature Name" : "Fillet 11" }
                    fillet(context, id + "FoFIsVSPNyMLmec_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([BKTDTMCaypPONC_query, SdmDbmcDOzbyVd_query, AaRvfpgKiBpTpA_query, DBALHDgSubzYKk_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FoFIsVSPNyMLmec_2(id));
        features.FjGkI1n29TOr4J5_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var yfewwTllJDUWuB_query;
                    yfewwTllJDUWuB_query=qCompressed(1.0,"&253$eJxlkVGTmyAUhf8MfUxGjK7xUREts6vJgm3XfXFU2IRtFFdJE/99UWc67fYBBric75wLX0IXPF/FMKUuqwEXg/wleDyoNrCRlbrUmmcGbcDlWLW1PF0rLVUXVboKYGr/X8mnXjC4AwdKEpIFT2WEjziLcIYK5gM1yJPsqssYwAVcAdFpqadZFVYA/9kwB+AowSbTWY5aDevhHiCKg5wcMlNQvRgWS8JDGxAeQAbh9gHE1nNK8uZVveCPTN9L+yYHceiN+8fc6ALigD3iHH0tcZaTvGACjD+Fbs5rAMJZY0Bwmix698S75Ptaaa1a6iLPJIsDhKlH99RHzerqg3iKut451fewSfwiK23V47serlzQxrTJfuBjXi5Cl0LnL/UGelvPAGqlLqLqVB+uCyNzADoci+Uf4Pza1KY76qxPZzAP/2bYCBAXxzfptsXufXj6nnwrbdpQToXpBm4dkMAozU7yldSPvXURb/pzlBkC9yBuGx/hm4Uv59v4Ei4U6H0y3NiuuVyb0QAT1QckyzFlGOW/AYpcurk=",id);
                    annotation { "Feature Name" : "Chamfer 16" }
                    chamfer(context, id + "FjGkI1n29TOr4J5_2", { "entities" : qUnion([yfewwTllJDUWuB_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FjGkI1n29TOr4J5_2(id));
        features.FA8UsSp2GNvkSwT_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WPsBaWSfofZKvT_query;
                    WPsBaWSfofZKvT_query=qCompressed(1.0,"&36b$eJx9U9ty2jAQ/ZntI4zlC5dHY8ugJhgiuQ30xWNbAkTAMkY0kK+vbCDtJJ28Sbva3XPOHn0befB0EvVl2mM5cFHL34JHtdoHVhvJd6Lk14iPTMyjlm+3OWQDl8dsn8v1KdNSlWGmMx9N7c+Z5FIJhhyYUTImsf+YhniO4xDHwZINQdVyLctsd/TdZgDLQJRa6ktTNcoAv1+YCzgcY4NqI49a1dfgAAKK/YTMYpNQlajbkYSPbCDcRwyhbg8i5oQBLZ0DX52KSZlar7IWs8pMPzTk20Yc2ANOgkmK44QkSybg+CJ0sbkCIJwVptF26vwo/ENZyP0pV1q3Qnm0R/t0QIc0owXlVNAV6yC364BW1Rd5F3Zipb944IHRZqNpLxgY8pEf4OYR64M8Mp3VOqFZcOM4hIj/VA9vk3jxnLM5ekttVeGzrk9cUN6o5M/TpkM7zm4WRR3qUu+21ncA94adFUTW05QkxS+1wIdYn1P7Bq3odpAH6HKx6LkvtpIPTDnKP9TbFkSXsKzcdX4eFePhMm4amPWyZzxPWiwfpnbsfrdvmORK7URWqmp0PZiqIZA4wZThIPnrSlJqdXcltfN/QFC7Ie1CMJsvP1MzWq2reovieLKQpOesG62CTbZfibpFOHo09kwbs92VYp5xb2gAeMav5puE1n8UcxBE2/ELQaU9TGa1+91rGXvA5o8k+QMDcxFv",id);
                    var UWdOSXFpYjYGml_query;
                    UWdOSXFpYjYGml_query=qCompressed(1.0,"&2fd$eJx9Usty2jAU/Rl1CWPZxsDSDxk0CYZIbgPdeGRLgChYRogW5+srG9rMJDPZSefee865j2/RCLxchW4XAS1BeRQ1FzzV6hTC2FmMLMaFlr8fmGuxgEIXcHlhp1LursxIVSfMsBAu3M+RvG0EhR5YEjzDWfhcJGiFsgRl8YZOgdJyJ2t2vIR+L8aAqI00bVcVMYD+f6gPUDJD1s1eXozSd3ACYoLCHC8zG1CN0L0k5pELMA8hhXAYgJR6SUxq78y312peF84fqcWysernru2eiAP6hPJ4XqAsx/mGCnD5JUy1vxvAnFaW6LDwvlfhua7k6VoqY9Sp80wCMiYTMiWMVIQTQbZ0AP2hB4xqvoj74Ci25ouEEbCz2RsSxBPbfBrGqEuiYyAv1DBtcsLiR49TkPIf6ultnq1fS7qCb4WrGnQz+soF4d2UwlXRMfRybrco4hGfjO4rfjfwj3CwBanzssB59VOt0Tkzt8J9WKuGAzgCsG0dchuLg+QTWw7LD/WuA9I2qRt/V96iajbdZB2BXS99Rau89/JBdeCOh2PbSanUUbBaNdH9YaumAGc5IhTF+fuF4tqoEBLX+ezejmPX6APMsvla4sDbdeOI9+y0Fbo3ET3bCyy6e/oLZDvyoQ==",id);
                    var rPscrfNpKnXmss_query;
                    rPscrfNpKnXmss_query=qCompressed(1.0,"&36b$eJx9U9ty2jAQ/ZntI4zlC5dHY8ugJhgiuQ30xWNbAkTAMkY0kK+vbCDtJJ28Sbva3XPOHn0befB0EvVl2mM5cFHL34JHtdoHVhvJd6Lk14iPTMyjlm+3OWQDl8dsn8v1KdNSlWGmMx9N7c+Z5FIJhhyYUTImsf+YhniO4xDHwZINQdVyLctsd/TdZgDLQJRa6ktTNcoAv1+YCzgcY4NqI49a1dfgAAKK/YTMYpNQlajbkYSPbCDcRwyhbg8i5oQBLZ0DX52KSZlar7IWs8pMPzTk20Yc2ANOgkmK44QkSybg+CJ0sbkCIJwVptF26vwo/ENZyP0pV1q3Qnm0R/t0QIc0owXlVNAV6yC364BW1Rd5F3Zipb944IHRZqNpLxgY8pEf4OYR64M8Mp3VOqFZcOM4hIj/VA9vk3jxnLM5ekttVeGzrk9cUN6o5M/TpkM7zm4WRR3qUu+21ncA94adFUTW05QkxS+1wIdYn1P7Bq3odpAH6HKx6LkvtpIPTDnKP9TbFkSXsKzcdX4eFePhMm4amPWyZzxPWiwfpnbsfrdvmORK7URWqmp0PZiqIZA4wZThIPnrSlJqdXcltfN/QFC7Ie1CMJsvP1MzWq2reovieLKQpOesG62CTbZfibpFOHo09kwbs92VYp5xb2gAeMav5puE6D+KOQii7fiFoNIeJrPa/e61jD1g80eS/AEDpRFw",id);
                    annotation { "Feature Name" : "Fillet 12" }
                    fillet(context, id + "FA8UsSp2GNvkSwT_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([WPsBaWSfofZKvT_query, UWdOSXFpYjYGml_query, rPscrfNpKnXmss_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FA8UsSp2GNvkSwT_2(id));
        features.F5PAfIzm6DvBnXV_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BLINUUJxiEOEXM_query;
                    BLINUUJxiEOEXM_query=qCompressed(1.0,"&32b$eJx9Usty4jAQ/BntEQrJD/BRCBFMYsNKXrKcXDKSgwNYxsjL4+tXBjZLKlW5ST2P7p6ZH0MP/GxUfY58noFsq0qp5LjWOwxJL/IsJlVd/LljqMXYLQIRkMVB7LLirRGm0OVIGIFhhL5GknOlOHTAjIVPYYxf0hGd03hEY7LkAdB18VaUYnu4UwqgSlOYc1s1FIB+fLgL6OiJWk3r4mB0fQMHgDCKk3AW24CuVH2lDOUQgVBiyCHs+mDcOBevPvLTIjxgo1N4LGo1qyz7vjV/bSQBf6YJmaQ0TsJkyRU4bJRZrW8CQslXttHUDaZHHG1Qcull2hi9Yz4ZWGVjTCgbsIAJcmcNwPh9qoJBjATeLNx5kiJd0ZOpG6mYtDb5K7XgtdBn0Huo7sBBt28bZFpvlSh1Nbw9bJkLyGy+tIPyGWqnzRzmMg+71834rP9ZQycHY+6MCCudvcyb1aRMe0wyxXLrpgM98B45v1Z4X66KXfO5BYP5PbODUNcBRlffJbhgq3LzXYYH7KLX5sMr74PiwI2oTfIgGNqxyYV+vkzi368Zn8NLiqxtu2U8/zerR5MdlNmi1owENi8AYZxQxilJ/t9zWBqNIUP51wFZNtNPHMJ1Ep6j8LRol0TWYper+rqk4Yu91LS9u78KBP3p",id);
                    var DWCKAsSIKxVANz_query;
                    DWCKAsSIKxVANz_query=qCompressed(1.0,"&32b$eJx9Usty4jAQ/BntEQr5BT4KIYJJbFhJS5aTS0ZycADLGHl5fP3KwGZJpSo3qefR3TPzY+iDn42qz3HAMpBtVSmVHNd6hyDuxb7FpKqLP3fMaTF6i0AHyOIgdlnx1ghT6HIkjEAwdr5G+LlSDLpgRqOnKEEv6YjMSTIiCV6yEOi6eCtKsT3cKQVQpSnMua0aCkA+PswDZPRErKZ1cTC6voEDgClBPJolNqArVV8pIzl0QCQRZBB2AzBu3ItfH9lpER2Q0Sk8FrWaVZZ935q/NpKAPROOJylJeMSXTIHDRpnV+iYgkmxlG029cHpE8cbhl16mjdE7GuCBVTZGmNABDanAd9YQjN+nKhwkjkCbhTfnqaMrcjJ1IxWV1iZ7JRa8FgYU+g/VHTjo9m2DTOutEqWuhreHLfMAns2XdlABddppU5d61EfedTMB7X/W0MnBmLkjTEt3L/NmNSnTHpVU0dy66UAfvMfurxXal6ti13xuQWF+z+w4TtcFRlffJXhgq3LzXYYP7KLX5sMr64PiwIyoDX8QDO3Y5EI/XybJ79eMzeEldaxtu2U0/zerR5MdJ7NFrRkJbF4IooQTygjm/+85Ko1GkEL5dUCWzfS5i5nm0TmOTot2SXgtdrmqr0savthLTdu7+wsJSf3m",id);
                    var YAhrEuhVupJmGQ_query;
                    YAhrEuhVupJmGQ_query=qCompressed(1.0,"&32b$eJx9Ul1zojAU/TPZRx0TPpTHiLFiC7oJq+sTE0ioVCEIca3++g3qdu10pg/MhHM/zjn33h9jB/w8yuYcuiwF6V5WQoppo0oM/UHoGEzIpvhzx1CH0VsEIiCKlpdp8XrkulDVhGuOYYi+RuJzLRm0wIIGT0GEX5IJWZJoQiJ/wzygmuK1qPi+vVNyICtd6HNXNeaAfPwwG5DJEzGatkWrVXMDR8CnBMfBIjIBVcvmShmIMQKBwJBB2HfB9GhdnObE3ldBi7VK4Klo5KI27IfO/LWRAOyZxP4sIVEcxBsmQbuTOtveBASCZX0HzG1vfsLhDsWXgdG91dT1R0bYFPuEjqhHuX8n9cD0bS69UYQ43q3sZZwgVZN33RyFpMK4ZGtiwGuhS6HzUN2Do/7QNEiV2kteqXp8e5gyG/iL5cbMyaWoGza1qE0dbF8X49LhZw29HEyZNfFpZR1EfsxmVTKggkqaGzMueAutXxk+VFlRHlOltSo/t6Ewv2f3EOpbQKv6uwQb7GWuv8voQQd8mGVDULRM80bHD4qhmZtYqefLLPq9TtkSXhJkfJst4+W/YT267KHUFGXmE8DkeSCIYkIZ8eP/9xxUWmFIUf51QoZNZicVeI7D92G5WXdb8re8zGVz3dL4xVxq0t3dX0sC/gk=",id);
                    var HfgBkwGjIgwndA_query;
                    HfgBkwGjIgwndA_query=qCompressed(1.0,"&32b$eJx9Ul1zojAU/TPZRx0TPpTHiLFiC7oJq+sTE0ioVCEIca3++g3qdu10pg/MhHM/zjn33h9jB/w8yuYcuiwF6V5WQoppo0oM/UHoGEzIpvhzx1CH0VsEIiCKlpdp8XrkulDVhGuOYYi+RuJzLRm0wIIGT0GEX5IJWZJoQiJ/wzygmuK1qPi+vVNyICtd6HNXNeaAfPwwG5DJEzGatkWrVXMDR8CnBMfBIjIBVcvmShmIMQKBwJBB2HfB9GhdnObE3ldBi7VK4Klo5KI27IfO/LWRAOyZxP4sIVEcxBsmQbuTOtveBASCZX0HzG1vfsLhDsWXgdG91dT1R0bYFPuEjqhHuX8n9cD0bS69UYQ43q3sZZwgVZN33RyFpMK4ZGtiwGuhS6HzUN2Do/7QNEiV2kteqXp8e5gyG/iL5cbMyaWoGza1qE0dbF8X49LhZw29HEyZNfFpZR1EfsxmVTKggkqaGzMueAutXxk+VFlRHlOltSo/t6Ewv2f3EOpbQKv6uwQb7GWuv8voQQd8mGVDULRM80bHD4qhmZtYqefLLPq9TtkSXhJkfJst4+W/YT267KHUFGXmE8DkeSCIYkIZ8eP/9xxUWmFIofg6IcMms5MKPMfh+7DcrLst+Vte5rK5bmn8Yi416e7uL0pH/gY=",id);
                    var LYcCxRhwXIpkBW_query;
                    LYcCxRhwXIpkBW_query=qCompressed(1.0,"&32b$eJx9Ul1zojAU/TPZRx0TPpTHiLFiC7oJq+sTE0ioVCEIca3++g3qdu10pg/MhHM/zj3n3h9jB/w8yuYcuiwF6V5WQoppo0oM/UHoGEzIpvhzx1CH0VsEIiCKlpdp8XrkulDVhGuOYYi+RuJzLRm0wIIGT0GEX5IJWZJoQiJ/wzygmuK1qPi+vVNyICtd6HNXNeaAfPwwG5DJEzEzbYtWq+YGjoBPCY6DRWQCqpbNlTIQYwQCgSGDsO+C6dG6OM2Jva+CFmuVwFPRyEVt2A+d+GsjAdgzif1ZQqI4iDdMgnYndba9DRAIlvVtMLe9+QmHOxRfBnuZa+r6IzPXFPuEjqhHuX/n9MD0bS69UYQ43q3sZZwgVZN33RyFpMKIZGtiwGuhS6HzUN2Do/7QNEiV2kteqXp8e5gyG/iL5cbY5FLUeU0talMH29e9uHT4eYZeDqbMmvi0sg4iP2azKhlQQSXNjRYXvIXWrwwfqqwoj6nSWpWf21CY37N7CPUtoFX9XUIPOuC7uAPMorf6Qy0bgqJlmjc6fhgZGuPESj1fZtHvdcqW8JIgI9xsGS//ufUos4dSU5SZTwCT54EgigllxI//33NQaYUhRflXiwybzE4q8ByH78Nys+7W5G95mcvmuqbxi7nUpLu7vwMR/gk=",id);
                    var IkhGxVJHBrFBvi_query;
                    IkhGxVJHBrFBvi_query=qCompressed(1.0,"&32b$eJx9Ul1zojAU/TPZRx0TPpTHiLFiC7oJq+sTE0ioVCEIca3++g3qdu10pg/MhHM/zj3n3h9jB/w8yuYcuiwF6V5WQoppo0oM/UHoGEzIpvhzx1CH0VsEIiCKlpdp8XrkulDVhGuOYYi+RuJzLRm0wIIGT0GEX5IJWZJoQiJ/wzygmuK1qPi+vVNyICtd6HNXNeaAfPwwG5DJEzEzbYtWq+YGjoBPCY6DRWQCqpbNlTIQYwQCgSGDsO+C6dG6OM2Jva+CFmuVwFPRyEVt2A+d+GsjAdgzif1ZQqI4iDdMgnYndba9DRAIlvVtMLe9+QmHOxRfBnuZa+r6IzPXFPuEjqhHuX/n9MD0bS69UYQ43q3sZZwgVZN33RyFpMKIZGtiwGuhS6HzUN2Do/7QNEiV2kteqXp8e5gyG/iL5cbY5FLUeU0talMH29e9uHT4eYZeDqbMmvi0sg4iP2azKhlQQSXNjRYXvIXWrwwfqqwoj6nSWpWf21CY37N7CPUtoFX9XUIPOuC7uAPMorf6Qy0bgqJlmjc6fhgZGuPESj1fZtHvdcqW8JIgI9xsGS//ufUos4dSU5SZTwCT54EgigllxI//33NQaYUhheKrRYZNZicVeI7D92G5WXdr8re8zGVzXdP4xVxq0t3dXwJW/gY=",id);
                    annotation { "Feature Name" : "Fillet 13" }
                    fillet(context, id + "F5PAfIzm6DvBnXV_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([BLINUUJxiEOEXM_query, DWCKAsSIKxVANz_query, YAhrEuhVupJmGQ_query, HfgBkwGjIgwndA_query, LYcCxRhwXIpkBW_query, IkhGxVJHBrFBvi_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F5PAfIzm6DvBnXV_2(id));
        features.FvkCHlsHqResuDl_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var OXDNDBKsGGxlGM_query;
                    OXDNDBKsGGxlGM_query=qCompressed(1.0,"&406$eJx9Utt6ojAYfJnspX4mgMAlIrTYgjZhbd0bvkBipQWCGNfD0zeAPe/2glOG+TMzmV8TA9zteXMKxyQFacErxpnfiNKB7igc41H3NBTGeJP/7bFuBSLA8h0t0/xxT2UuqimV1IEh+o7Ep5oTqIE5Dq6CyLlNpt7Ci6Ze5K6IDUSTP+YVLXYO6gZTwCuZy1PLmlDgvX0QHXjTK09p2eQ7KZp+0QIu9pw4mEcKEDVvui0DNkEgYA4kEA7HwN9rZ6M5kOMy2DlSJPCQN3xeq923rfluEAPkxovd68SL4iBeEQ52z1xmm15AwEg21MBMt2cHJ3xG8XkkRd0KxmNsYgvbmOIMM8zxmgygPtRBwdfyHXQvYmzgP824bUWIOs9LfREnSNTeUTZ7xjFT7sm9pxZbp1/IA2gPTcVPhSg4rUQ96V8USwfufLF6P8GgkuJygqg9E6xhHRuO/lnvq6TBGvhEm7q40rZsvc+uq2R0cZKp8J5C7XfmbKssL/epkLIvwAfbCL36RvpwAA3wM27+iBtA9WGjgnMtZct3XK/9i5gg3xFJGxl/0A0p8NlS3Jyvo4f7lCzgOVGj2ko4i6SjfvNqAV+KeXgny8A0ylk6buP386Lgskt/cqua2aePLuXH/f1jkPD/QY7uwiDO/ogHbxvJY4LegmyNw9NphI8mf8qZpeiIf+G3hk7TqtYf0+Mku7JXUWfotRQXS59oA81SPKYuDtRekP2zcjw7iMA2DFqE5eq+9exuaLnmjaJo5gu6Mz2U",id);
                    var JzBdTUOxqIqJas_query;
                    JzBdTUOxqIqJas_query=qCompressed(1.0,"&406$eJx9klt3ojAUhf9M5lGXCSDwiAgttqBNGFvnhRVIrLRAEON4+fUNYO8zfeCWwz7Z3875NTHA3Z43p3BMUpAWvGKc+Y0oHeiOwjEedU9D1Rhv8r99rVuBCLB8R8s0f9xTmYtqSiV1YIi+V+JTzQnUwBwHV0Hk3CZTb+FFUy9yV8QGoskf84oWOwd1jSnglczlqVVNKPDePogOvOmVp7xs8p0UTb9oARd7ThzMI1UQNW+6LQM2QSBgDiQQDsfA32tnozmQ4zLYOVIk8JA3fF6r3bctfNeIAXLjxe514kVxEK8IB7tnLrNNbyBgJBtqYKbbs4MTPqP4PJKibg3jMTaxhW1McYYZ5nhNBlAfGkBxbeR71b24sYH/NOO2FSHqPC/1RZwgUXtH2ewZx0zhk3tPLbaoX8QDaA9NpU+FKDitRD3pX5RKB+58sXo/wqCS4nKEqD0UrGEdG47+2fCrpcEa+ESburjStmy9z66rZHRByVR6T6H2O3O2VZaX+1RI2U/AB26EXsGRPhxAA/xU10HB1/LnDibAY9dSVL7jeu0vxAT5jkjayPiDbUiBz5bi5nwdPdynZAHPierTjoSzSDrpN1QL+FLMwztZBqZRztJxm76fFwWXXfiTWzWZffjoMvy4v3/MEf4/x9FdGMTZH/HgbSN5TNBbji0VPJ1G+Gjyp5xZSo74F30LdJpWtf6YHifZlb2KOqDXmbggfZINNEvpmLo4UHtB9s+J49lBBLZh0CIsV/cts7uh5Zo3SqKZLwMWPZQ=",id);
                    annotation { "Feature Name" : "Fillet 14" }
                    fillet(context, id + "FvkCHlsHqResuDl_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([OXDNDBKsGGxlGM_query, JzBdTUOxqIqJas_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FvkCHlsHqResuDl_2(id));
        features.FjTXIafoyBJGb4r_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var sPMXAAuysqAfEG_query;
                    sPMXAAuysqAfEG_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F0QMITcZoXEqNtx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$1yy0Rx7ejid8topR4C6S4$FACER6R7R8CbA1S11.9$FOero7AjTl4eqs3_2opChamferRbSa$BLEND_FACE",id);
                    annotation { "Feature Name" : "Fillet 15" }
                    fillet(context, id + "FjTXIafoyBJGb4r_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([sPMXAAuysqAfEG_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FjTXIafoyBJGb4r_2(id));
        features.FCsWlgutnxGZvYC_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var wkiIAJIYZyTzjf_query;
                    wkiIAJIYZyTzjf_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fq6S5qk2iqWMKyx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$qFGpv9q1QwOWR5R6R7R8S7$isStartFR9CcA1S11.9$F86LbToDKcqhe9K_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    var jVJwRDDmYZMfPF_query;
                    jVJwRDDmYZMfPF_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fq6S5qk2iqWMKyx_2wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$a1OzxsjWs591R5R6R7R8S7$isStartFR9CcA1S11.9$F86LbToDKcqhe9K_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 17" }
                    chamfer(context, id + "FCsWlgutnxGZvYC_2", { "entities" : qUnion([wkiIAJIYZyTzjf_query, jVJwRDDmYZMfPF_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FCsWlgutnxGZvYC_2(id));
        features.Fmk1Wa2RNqJC7h6_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var mumNDwnOgLdbFm_query;
                    mumNDwnOgLdbFm_query=qCompressed(1.0,"&28d$eJxlkltz2jAQhf/M9hEGGWzg0RcZnAZjJDWUvHiEpYADWMYWt/z6Cps2meZN2tXZc/Yb/fBsWJxkdZs5dA3rvSyEFGGlDi7ye6aGLBB5zQ/rfHPiOldFwDV30cz63mG3UlLUhzmJJlHsPqcBTnAc4Nhf0TGoKt/kBd/XzWCbcpCFzvXtrvI44H8XOgAcTLBJs81rraq2OAKfYJdF89g0VCmrxjISngWRcBFFqOtAuEuswgov+mVZPr2xtHfJKzkvjfvxvmIzSAD9iZk/TXHMIraiEuqd1Nm2DRAJmnX74MRCzAoPFYyOtSqJTRwyJCM6hLymmleakbGftbZjCMlxvunXwYX+fo+wm/ZUia+6OglJsntwN0kfGz34RoVWDwxrELLKzy3ze4WgO11ikT4ZtG/+un9adiSE13i2O4/YJBmd8et72iMZEUSa9B00ACdEwXGa6GwT/SK2PzRMQ9fH/01BIwhPh8XCXl7DMfvAp32KTGIOdIkTljYKm1j9L7KOZXWHZuW1UnvJC1V67cHIBuDPk9X3sIbPSy+eeo4lX3eb2ZNKkSr9LT+8yapx857NL2kI/QE6qM8J",id);
                    var QgHhNzdSIaTgwN_query;
                    QgHhNzdSIaTgwN_query=qCompressed(1.0,"&28d$eJxlkklzozAQhf9Mz9EuBMbLEbBwSALGkiYe50LJSLHxggjI2/z6kcGz1OQmdev1e/2VvvkuLE6yvsVDuob1QZZCirBWRw8FlqkhG0TR8OO62Jy4LlQ55Zp7KLa/dtitkhQ5MCfRLEq812yKU5xMcRKs6ARUXWyKkh+adrBLOchSF/p2V/kc8J8LHQCezrBJsy0arequOIaAYI9F88Q0VCXr1jISvg2R8BBFqD+EcJ/apR1e9Nuyev5gmXUpajmvjPvnfcV2kAD6glnwlOGERWxFJTR7qfNtFyASNO87MEyEiEsflYxOtKqIS4ZkRMZ0BEVDNa81I5Mg72wnEJLP+cZpphf6YxdhL7NUha+6PglJ8ntwL80eGz34RqVWDwxrELIuzh3ze4WgO11iE4cMuje/3f9a9iSE1yTen8dslo7P+H2XWSQngkiTvocGoN1g/xKj7zvCV8QNRoZp6AX4vyloDOHpuFi4y2s4YT/x6ZAhk5gDXeKUZa3CJbbzj6xn2/2RWXmt1EHyUlV+dzCyAQTzdPU1rOHzZiVP/tCW7/tN/KwypKpgy48fsm7d/FfzS1pCvwBKns8e",id);
                    annotation { "Feature Name" : "Chamfer 18" }
                    chamfer(context, id + "Fmk1Wa2RNqJC7h6_2", { "entities" : qUnion([mumNDwnOgLdbFm_query, QgHhNzdSIaTgwN_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fmk1Wa2RNqJC7h6_2(id));
        features.FJ5g04zRnseASRi_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BcaWecyUNPxnVp_query;
                    BcaWecyUNPxnVp_query=qCompressed(1.0,"&295$eJx9UUtz2jAQ/jPbIwzyC3yUbTlxGhsqaULpxSNbAlzAcmxRQn99ZWg703QmN612v9fup8iHL2fVX3OfVSBV3/xQMu31CTvxLA8YckA2gzhVze4sTKPbRBiBUe783+HXTjHkwpJmD1mBn8uErEiRkCLesBB03+yaVhwH7FlinwlQrWnMdURFAsjfgnlAkgdi3eybwej+/rmAmBLMs2VhG7pT/U0yk5EDmcSIITQNID2snNZJL+Zl3T1teTm7NL1adlb9dYx4I5LAPhMeP5ak4BnfMAXDQZl6fzeQSVZboqCQMm8j1HIWVtoYfRo9U58GdE4XNKQVramkik2QO3XB6O6DvgdHtTUfDPhgd7M31I/nNnyKYzIOsTk0AzOiNykN4/qeMYSUvi537pBc2NfvGcHlTHfkzfRnqWg9bgmvypHhJofGQ1GHutTD6F8DfwgnCtLncx6tvY15CqrHipXot7Ua2Mup0+0iugZ4hCLxDou2FozTpP7287DVykPuCLanZWuy4jcf7xQnjj+d2xSV1kclWt1F94dFhZAVnFBGYv4LdQrPeA==",id);
                    var JGeurXIJcTjokW_query;
                    JGeurXIJcTjokW_query=qCompressed(1.0,"&295$eJx9Ud2TmjAQ/2e2jzqGL4/HAOEOe6BNmPPsCxNIVKoQhFhr//oG7d1MrzP3ls3u72v3S+DCt7Psr6nLShCyr39KEfeqwVY4Sz2GLBD1wJuy3p25rlUbcc0xSq3/O/m1kwzZsKTJY5Lh5yIiK5JFJAs3zAfV17u65ccBO4bYZRxkq2t9HVEBB/JeMAdI9EiMm309aNXfPx8gpATnyTIzDdXJ/iaZiMCCRGDEEJp6EB9WVmvFF/2y7hbbvJhd6l4uO6N+GiPeiASwryQPnwqS5Um+YRKGg9TV/m4gEawyRF4mRNoGqM2ZXyqtVTN6pi716Jw+UJ+WtKKCSjZB9tQGrbpP+g4c5VZ/MuCC2c1eUzecm/AxDsk4xOZQD0zzXsfUD6t7Rh9ielru7CG6sNcfCcHFTHXkl+7PQtJq3BJeFSPDTQ6Nh6IWtamD0b8G3ggnEuLncxqsnY1eeOVTyQr011oFDV/vXxr35PLFq4Ei/gGLtgaM46j6/vuwVdJB9gg2p2VrsspvPj4oTix3OjcpSqWOkreqC+4Pg/IhyXJCGQnzP4fXz6Q=",id);
                    annotation { "Feature Name" : "Chamfer 19" }
                    chamfer(context, id + "FJ5g04zRnseASRi_2", { "entities" : qUnion([BcaWecyUNPxnVp_query, JGeurXIJcTjokW_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FJ5g04zRnseASRi_2(id));
        features.F1pcPGjHTWYWb3s_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var BIiXKdgItIqFic_query;
                    BIiXKdgItIqFic_query=qCompressed(1.0,"&258$eJx9UduOmzAQ/ZnpY1eYW5ZHLial3ZB0jNpsX5DBTuJugllwlObv15BtVKnSPnrOzLn5UxLA97McrquQNdAcZSekyAd9iknq2BlxQaiRnxq1P3OjdJdxw2Oycv9HqmsvGfFgjcWyKOOnOqMbWma0TJ9ZBHpQe9Xx4zgTB4yD7Iwy1+kq4UDvD+YDzZbUujmo0ejhNnyEFGlcFevSArqXwyxZiMSFQsSEEfIQQv6ycTs3v5gfP/uvu6p2LmqQ696qv04RZyIB7But0i81LauiemYSxhdp2sPNQCFY+xBAWAqx6hLSVSyyvg8GAwxxgY9sAWpkhg8mxyhtb8IR5Pi63ntjdmHb3wWNa0f39I8ZzkJiO1mPN/V7pveGi87oW8NIpjbRRQ/92J+q+auFETbYokDJPhPPxmu0Mfr0wYoHRvcf4D4c5c4gcTBIF7bnPE7pvEZ8GwdJeHc7I3eSf4Kq4zbZNtdfzjI0IamJ1Tvw004O9pRD8mQ/fI76BkZ4vXk=",id);
                    var xPVKvcdwOWOtRB_query;
                    xPVKvcdwOWOtRB_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$6NddMnB1nTS9rightR5R6R7R8S7$isStartFR9CcA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FilXBXbyZ0G6t61_1opChamferRcSa$BLEND_EDGE",id);
                    var YWlHRTZesoiyZE_query;
                    YWlHRTZesoiyZE_query=qCompressed(1.0,"%B5$QueryM6Sb$blendedFromA1C0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FkP2n2FwtVWpJfT_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$6NddMnB1nTS9rightR5R6R7R8S7$isStartTR9CcA1S11.9$FRqOg3sDwSXjIEA_0opExtrudeRcS8$CAP_EDGESb$blendedIntoA1C0M5R1R13R5C7S4$FACER7R8R9R16RcSa$SWEPT_FACER5R6R7R8R9CcA1S11.9$FV0NHB62eZkgMJo_1opChamferRcSa$BLEND_EDGE",id);
                    var KRpPFwxyEZPXWO_query;
                    KRpPFwxyEZPXWO_query=qCompressed(1.0,"&258$eJx9UdtymzAQ/ZntYzOIm8MjF5GQxthdMWnTF0Yg2VZtIwLyuP77CJx6OtOZPGrP7rnpSxLA95McLsuQNdAcZCekyAd9jEnq2BlxQaiRHxu1PXGjdJdxw2OydP9HqksvGfFghcVDUcbPdUbXtMxomb6yCPSgtqrjh3EmDhgH2RllLtNVwoHeHswHmj1Q62anRqOH6/AeUqRxVaxKC+heDrNkIRIXChETRshdCPl+7XZufjYvP/qnTVU7ZzXIVW/V36aIM5EA9o1W6WNNy6qoXpmEcS9Nu7saKARr7wIISyGWXUK6ikXW985ggCEu8J4tQI3M8MFUGKXtVTiCHN9WW2/Mzuzn74LGtaN7+scMJyGxnazH6/oj00fDRWf0tWEkU5voood+7E/V/NXCCBtsUaBkX4ln4zXaGH38ZMUDo/tPcB8OcmOQOBikC9tzHqd0XiO+jYMkvLmdkRvJP0FfnPIxCV35a79dPumaWL0dP27kYE85JM/2w+eo71BavW4=",id);
                    var kaqXEgkyzlHrnA_query;
                    kaqXEgkyzlHrnA_query=qCompressed(1.0,"&258$eJx9kUtvozAUhf/MnWUrDISUJQ/T0jYkvUad6WyQwU7iSYIpOErz72tIJxpppC59X+d8xz/iGbwcZX9eBKyGei9bIUXW60NEEsfWiAtCDfxQq82RG6XblBsekYX7f6c8d5IRD5aY3+dF9FyldEWLlBbJGwtB92qjWr4fpsMzxkG2RpnzuBVzoNcH84Gm99S62arB6P5SvIMEaVTmy8I2dCf7STIXsQu5iAgj5DaAbLdyWzc7mdef3eO6rJyT6uWys+rvI+J0SAB7omXyUNGizMs3JmHYSdNsLwZywZpbH4JCiEUbk7Zk4V6uDc4wwDnesTmogRnemxLDpLnohpDh+3LjDemJ/fqT06hydEc/TH8UEpvRebSqvpC+As5boy8BIxnDRBc99CN/TOavFoZYY4MCJbshnqWrtTH68M2IB0Z3SJxvRmZgv2FreZK5zTmLEjoNEd/yIAmudqfO9cQ/pK9O8RAHrvy92ywedUV0l2z5YS17u8ohfrYfPrF+AirsvW4=",id);
                    var BgIAaBvcFPsxmg_query;
                    BgIAaBvcFPsxmg_query=qCompressed(1.0,"&272$eJx9UktzmzAQ/jPbYzMIDA5HHiIhDdhdMWnTCyOQbFPbiAh5XP/7CuymnelMTprVrr7X6lPsw9eT1JdiyRpoDrIXUmRaHSOSOEXAiAuiG/mx6bYnbjrVp9zwiBTu/53qMkhGPFhh/pCX0XOd0jUtU1omrywEpbtt1/PDOAP7jIPsTWcu06uYA30v2AJo+kCtml03GqWvl/eQII2qfFXahhqknilzEbuQi4gwQu4CyPZrt3ezs3n5Njxtqto5d1quBsv+NlmcgQSwL7RKHmtaVnn1yiSMe2na3VVALlh750FQClH0MekrFho1oI8BLvGeLaEbmeHaVBgm7ZU2hAzfVltvTM/s+8+cRrWjBvrL6JOQ2E7Co3V9c3TLN++NuuaLZMoSXfRwES2mYP5wYYgNtihQss/Es+YaZYw6InE+mFrAQW7MBwM+2DXsDPrJ0uacRQmdh8jCGkISvOudOzdtzLcrTSnaU2khdUr+gv8TwotTPsaBK3/st8WTqokakh0/bqS2oBziZ/sV5hh+A6MqxMw=",id);
                    annotation { "Feature Name" : "Fillet 19" }
                    fillet(context, id + "F1pcPGjHTWYWb3s_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([BIiXKdgItIqFic_query, xPVKvcdwOWOtRB_query, YWlHRTZesoiyZE_query, KRpPFwxyEZPXWO_query, kaqXEgkyzlHrnA_query, BgIAaBvcFPsxmg_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F1pcPGjHTWYWb3s_2(id));
        features.FKXNyWYchtAjWSC_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFKXNyWYchtAjWSC_2 = { "ixsj4Kt7JZiZ.bottom" : [-0.007435649633407593, 0.0, -1.0, 0.0, -0.001235649633407606, 0.0013643503665923939], "ixsj4Kt7JZiZ.top" : [-0.007710048280335627, 4.999999999999999E-4, -1.0, -1.2246467991473532E-16, -0.0015100482803356366, 0.0010899517196643616], "ixsj4Kt7JZiZ.left" : [-0.006199999999999987, 3.795467782765627E-4, -1.8369701987210297E-16, 1.0, -3.795467782765627E-4, 1.2045322172343732E-4], "ixsj4Kt7JZiZ.right" : [-0.008799999999999987, 3.795467782765627E-4, -1.8369701987210297E-16, 1.0, -3.79546778276563E-4, 1.2045322172343732E-4] };
                    {
                    }
                    var lDYbfGuesnnoRY_query;
                    lDYbfGuesnnoRY_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 17" }
                    var sketch = newSketch(context, id + "FKXNyWYchtAjWSC_2", { "sketchPlane" : qUnion([lDYbfGuesnnoRY_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "ixsj4Kt7JZiZ.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "ixsj4Kt7JZiZ.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "ixsj4Kt7JZiZ.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "ixsj4Kt7JZiZ.right", { "construction" : false, "index" : "4" });
                    {
                        var ILXQLpncsAHJFb_query;
                        ILXQLpncsAHJFb_query=qCompressed(1.0,"&34e$eJx9UcmS2jAU/JmXIxTyCkdjZMaZsTGSMgy5uLwIMItlbLHl6yObzBSTVOYglZbX/bpffxubMD/x+haYNIWc18WZ514tDo7uDgKTDNqdIg3yokkOabE+JbIQ5SSRiYMC7d8fdqs4RTrMiD/1Q+clnuAIhxMcuks6AlEX66JM9o2DOuIEeCkLeWtR4wTwx4UagCdTrDRtikaK+v44BJdgh/mzUH2IitddSz8fa+DnDqII9S3wrmGwOw/ZNBqe8c9tPLgUNZ9VqvuxNdoR5UCfMXOfYhwyny0ph2bHZba5C/Bzmikiy0OT41Mks7X/IxVSigMxXVsp8xwXE5sMycjN7l1H4J0O87m5uHoj9guf9jESFb7K+pRzkimbdIEjFndAkyDjAd1Ddt9WBKkQe56UohrfDwpmgDuLlmpQFkHttIlGdGI4RpeMSazPGnocvF2klZp3ka+L6vuKxQOSkZxw5aaHDLDCPA/KMSoZHX2mIIj/qexpqK+DFNVXBQbs+Up+VWGCCnojP7xSG4qGyqSW7EEwGoJHjrO13kwu9G3rY6dV3KbsRN2suhaP1tH/rRtnPyxeFtGK74uLFaN363ChZBlU+bxm6fbv4b+rSB32HArEWKMPzF0HRnaXtgWvmDD89piYPlCoVK0MlNwR+CHDhGKX/QZPkgKc",id);
                        skConstraint(sketch, "ixsj4Kt7JZiZ.firstSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.bottom.start", "externalSecond" : qUnion([ILXQLpncsAHJFb_query]) });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.top", "localSecond" : "ixsj4Kt7JZiZ.left" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.bottom", "localSecond" : "ixsj4Kt7JZiZ.top" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.left", "localSecond" : "ixsj4Kt7JZiZ.right" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.top" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.bottom.start", "localSecond" : "ixsj4Kt7JZiZ.left.start" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.bottom.end", "localSecond" : "ixsj4Kt7JZiZ.right.start" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.top.start", "localSecond" : "ixsj4Kt7JZiZ.left.end" });
                    }
                    {
                        skConstraint(sketch, "ixsj4Kt7JZiZ.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.top.end", "localSecond" : "ixsj4Kt7JZiZ.right.end" });
                    }
                    {
                        var hrXRlLjlEAzgDV_query;
                        hrXRlLjlEAzgDV_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$6F1DqHPtcgIUleftR5C7S4$FACER7R8R9CcA1S11.9$FumQQ5WxF9TzEul_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                        skConstraint(sketch, "ea3m2pfCVy7G", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "externalFirst" : qUnion([hrXRlLjlEAzgDV_query]), "localSecond" : "ixsj4Kt7JZiZ.top.end" });
                    }
                    {
                        var FrazbVOfjcqArr_query;
                        FrazbVOfjcqArr_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FxNMkv8TGP8vEZj_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$6F1DqHPtcgIUrightR5C7S4$FACER7R8R9CcA1S11.9$FumQQ5WxF9TzEul_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                        skConstraint(sketch, "cLGZbuSjaepC", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "externalFirst" : qUnion([FrazbVOfjcqArr_query]), "localSecond" : "ixsj4Kt7JZiZ.top.start" });
                    }
                    {
                        skConstraint(sketch, "RG1vgioHvrO8", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "ixsj4Kt7JZiZ.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -3.1183879247689763, "labelDistance" : -0.002625702367840444 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFKXNyWYchtAjWSC_2);
                    skSolve(sketch);
                }
            };
        try(features.FKXNyWYchtAjWSC_2(id));
        features.FlC4o6jkRK5iT6v_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var IJDhYAtPHjrIJM_query;
                    IJDhYAtPHjrIJM_query = qSketchRegion(id + "FKXNyWYchtAjWSC_2", true);
                    var FpZMaIJXGbWHNe_query;
                    FpZMaIJXGbWHNe_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Extrude 18" }
                    extrude(context, id + "FlC4o6jkRK5iT6v_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([IJDhYAtPHjrIJM_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([FpZMaIJXGbWHNe_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FlC4o6jkRK5iT6v_2(id));
        features.F0wFnv7Eub72AuC_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var BZjRHtcUCoBtlK_query;
                    BZjRHtcUCoBtlK_query=qCompressed(1.0,"&1bb$eJx9UEtTgzAQ/jPr0Y5QoO0RQloRCzXJTKUXJpBY0lcQUpV/L5QZL870uPvtfq+HwIW3q2y6tUstG4Rq+blQ+ys3Sl9Cbrhvre3/COtqSa0ppCRaRYn/mod4g5MQJyijC9CN2qsLP7W+g556Yg7yYpTphq+AA/4bqAM4XGFaQKVao5txOQdEsM+iNOkBXcvmJhmJwIZI+Ba1rIkHy/g96bZZWRn/sKUot79VI9O6V/8c4tyIBNAYM/Sc44RFLKMS2qM0ZTUaiAQteyL10x6c2MxedmpXaGP0efBMHOISj8zInHBSkJII+mjZkykYXd/BHTjJD3PnwIW+m8oQB3l9+CANs/EIFWOwBSxPyNHe4UhiVzHvK7d1jX9McxWSFH2TdIs3LB8efwFIjo81",id);
                    var TZahtXprPoLUqy_query;
                    TZahtXprPoLUqy_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    var hIGxVInftJhghP_query;
                    hIGxVInftJhghP_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Mirror 1" }
                    mirror(context, id + "F0wFnv7Eub72AuC_3", { "patternType" : MirrorType.PART, "operationType" : NewBodyOperationType.NEW, "entities" : qUnion([BZjRHtcUCoBtlK_query]), "faces" : qUnion([]), "instanceFunction" : try(featureList({})), "mirrorPlane" : qUnion([TZahtXprPoLUqy_query]), "defaultScope" : false, "booleanScope" : qUnion([hIGxVInftJhghP_query]), "fullFeaturePattern" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.F0wFnv7Eub72AuC_3(id));
        features.FnQW0MvZurEPlaa_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var iFOyOCSpJJlViz_query;
                    iFOyOCSpJJlViz_query=qCompressed(1.0,"&1bb$eJx9UEtTgzAQ/jPr0Y5QoO0RQloRCzXJTKUXJpBY0lcQUpV/L5QZL870uPvtfq+HwIW3q2y6tUstG4Rq+blQ+ys3Sl9Cbrhvre3/COtqSa0ppCRaRYn/mod4g5MQJyijC9CN2qsLP7W+g556Yg7yYpTphq+AA/4bqAM4XGFaQKVao5txOQdEsM+iNOkBXcvmJhmJwIZI+Ba1rIkHy/g96bZZWRn/sKUot79VI9O6V/8c4tyIBNAYM/Sc44RFLKMS2qM0ZTUaiAQteyL10x6c2MxedmpXaGP0efBMHOISj8zInHBSkJII+mjZkykYXd/BHTjJD3PnwIW+m8oQB3l9+CANs/EIFWOwBSxPyNHe4UhiVzHvK7d1jX9McxWSFH2TdIs3LB8efwFIjo81",id);
                    var dhfYYlWlAsPUfe_query;
                    dhfYYlWlAsPUfe_query=qCompressed(1.0,"&218$eJx9UctOwzAQ/JnlCMJpHvSYOi6E0qTYkUq4RE5sqEsbB8cp9O9xGwkJIfW4OzuzO7NXswCeB2mOy5DVIKRRBynmRu/x7TJgyAOher6v1fvArdJtwi2P0dL7jxTHTjI0gZym92kWP1UJWZEsIRku2RS0Ue+q5bs+9s/CHGRrlT2eWDMO5LdgPpDknrhbNqq32ozNO8CUxEWaZw7QnTTnlamYeZCKGDGEbkKYL16y47psNjberhmuvC9lZN657Z8ng2chAWxBCvxQkaxIi5JJ6D+kbTbjAalgjRNS3/3WX9jo8VW91traMQwa0JBG9I5OaU0bKqhk12hyMwGruwu4Dzv5Zi8MBOCy2Vga4MiZn+VJOQ7hZjQ2hfkO+zrcftBFoIrwUHm6I9/WDELSxiXJ1mRVVGdiQBE/sVkDqu0tbxuZ8b37C6A/grdf8/YQkaGOvHjA1UR3K26tNK0T9AHnq/IHt8atQA==",id);
                    var ecpETAvBUhdIyy_query;
                    ecpETAvBUhdIyy_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    annotation { "Feature Name" : "Boolean 1" }
                    booleanBodies(context, id + "FnQW0MvZurEPlaa_3", { "operationType" : BooleanOperationType.SUBTRACTION, "tools" : qUnion([iFOyOCSpJJlViz_query, dhfYYlWlAsPUfe_query]), "targets" : qUnion([ecpETAvBUhdIyy_query]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FnQW0MvZurEPlaa_3(id));
        features.F97n5dziDa7znEk_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var DhXaSWagvozSqS_query;
                    DhXaSWagvozSqS_query = qSketchRegion(id + "F5qDA46NENLVOU6_0", true);
                    var xIAsSDWKApBnfu_query;
                    xIAsSDWKApBnfu_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 17" }
                    extrude(context, id + "F97n5dziDa7znEk_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([DhXaSWagvozSqS_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(5.5 * millimeter), 'expression' : "5.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([xIAsSDWKApBnfu_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.F97n5dziDa7znEk_2(id));
        features.FOyaWa0dm30PXcZ_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var motdXzQGWaLdDm_query;
                    motdXzQGWaLdDm_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F5qDA46NENLVOU6_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$UmejJMnE4Y1lR5R6R7R8S7$isStartFR9CcA1S11.9$F97n5dziDa7znEk_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    var SGmpXYYWuLVqmS_query;
                    SGmpXYYWuLVqmS_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F5qDA46NENLVOU6_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$gv4sOiUu0kvhR5R6R7R8S7$isStartFR9CcA1S11.9$F97n5dziDa7znEk_2opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 20" }
                    chamfer(context, id + "FOyaWa0dm30PXcZ_2", { "entities" : qUnion([motdXzQGWaLdDm_query, SGmpXYYWuLVqmS_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FOyaWa0dm30PXcZ_2(id));
        features.FjrloHH9YJIzJ0K_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var QUikUbOyJLCrDX_query;
                    QUikUbOyJLCrDX_query=qCompressed(1.0,"&1c4$eJx9UMtuwjAQ/JntsQjnBT0ax4GIJlA7fXCKnNiAW4hD4qiFr28CUi+VOO7O7OzMPMx8eOlUc04CjhyQuhXHQu86YbWpQmEFRonzH8nOteLIhRWL53GKn/OQrmka0pRs+BOYRu90JQ4t9sg48bkAVVltz8PVTAD9G7gHNJxTXsBet9Y0t+UUCKM4i1dpD5haNdeXsZw5EEuMOEKjACLuhoRV7kluu3JR5eNv3ahV3X8/DXGuQhL4kmZkkdM0i7MNV9B+KVvubwZiycte6DNxX0t8qkp97ApjrTkOnpnHfBawCZsywQpWMskfkTNywZr6Du7BQW3tHYIPfTd7yzwS9OEjTOhA4hPQLbeisRGbkuKW8Qki+WaWl0X68V7wNbrkjqnpj206qVgxtITX+aDwC12ukjA=",id);
                    var xjGPfjrxqnxDRP_query;
                    xjGPfjrxqnxDRP_query=qCompressed(1.0,"&296$eJx9UUtz2jAQ/jPbIwzyA8JRtmViqA1ZuUNz8tiWCErAMrZI4N9XhrYzTWdy02r3e+1+C3x4Osvumvq8AiE79S5F3OkjdcJJOuXEAaH68lipl3NplG6i0pSUpM7/nfzaSk5cWGOySDL6vYjYhmURy8JnPgfdqRfVlIeeepbY5yXIxihzHVBBCexvwT1g0YJZN3vVG93dPx8gREbzZJ3Zhm5ld5NMROBAIijhhIynEHM3CrFxT2J3rh+bYvKhOrlurfppiHgjEsBXLA8fC5blSf7MJfRv0tT7u4FE8NoSvabuj5qemlodz5U2Rh8Hz+jjFGf4gHOssEaBko+IO3bB6PaLvgcHuTNfDPhgd7M36IczGz6mIRuG+AxUz03ZmRjnYX3POIc4uwTL/n25XbItkkVBdMsupjsLifWwJbopBoabHBkOhQ666FHyr4E/hCMJcfTTe4qqt5P56OjkUji/rdXjEfFgtb0uAqGPu9cmsnBSfsKTHcQXTLNVnEazpqrW3kBgz8u3bJPfvHyGjZzpeGajVFofZNnoNrg/LMyHlOGC/QIL89Bh",id);
                    var uxGMWbWWagofpa_query;
                    uxGMWbWWagofpa_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    annotation { "Feature Name" : "Extrude 20" }
                    extrude(context, id + "FjrloHH9YJIzJ0K_2", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([QUikUbOyJLCrDX_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([xjGPfjrxqnxDRP_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([uxGMWbWWagofpa_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FjrloHH9YJIzJ0K_2(id));
        features.F8Fj0kJ41xSvkf6_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var hVICYBZArgLyFR_query;
                    hVICYBZArgLyFR_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    var TvxMRoOqQUTmwg_query;
                    TvxMRoOqQUTmwg_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx15WT3yiBKtYBM6HU5MIFFjlWAI09pfX5CZXjrjcffb/V5PgQdvndC3rUctG7hs2aWUh44ZqeqIGeZbW/s/kt0aQS0HUoJXOPFfiwjtUBKhJMzpApSWB1mzc+u74bQnZiBqI81t+AoYoL+BuoCiFaIlHGVrlB6XcwgJ8jOcJj2gGqHvkpgHNmDuW9SyJjNYUicKSe1c+b6r4rqYfkkt0qZXvw5x7kQc6AZlYVygJMNZTgW0n8JUx9EA5rTqiU5b573yr3UlL12pjFGXwTNxiUdm5IXMCSMlqQinz5Y9ccCo5gHuwlnszYMDD/pujoa44awPH6RRPh6F5RhsAcuTPqs4XuRr/LOebgpbNejb6I4LUvZN0g+0y4rh8Rc17o8/",id);
                    annotation { "Feature Name" : "Boolean 2" }
                    booleanBodies(context, id + "F8Fj0kJ41xSvkf6_3", { "operationType" : BooleanOperationType.SUBTRACTION, "tools" : qUnion([hVICYBZArgLyFR_query]), "targets" : qUnion([TvxMRoOqQUTmwg_query]), "offset" : false, "offsetAll" : false, "entitiesToOffset" : qUnion([]), "offsetDistance" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "reFillet" : false, "keepTools" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.F8Fj0kJ41xSvkf6_3(id));
        features.FYjAhPGXQ2J7jse_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var UdKDuSLgPBdpru_query;
                    UdKDuSLgPBdpru_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    var mnBfLKSFsSAAPZ_query;
                    mnBfLKSFsSAAPZ_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    var WgNScpwpqCTPQM_query;
                    WgNScpwpqCTPQM_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx15WT3yiBKtYBM6HU5MIFFjlWAI09pfX5CZXjrjcffb/V5PgQdvndC3rUctG7hs2aWUh44ZqeqIGeZbW/s/kt0aQS0HUoJXOPFfiwjtUBKhJMzpApSWB1mzc+u74bQnZiBqI81t+AoYoL+BuoCiFaIlHGVrlB6XcwgJ8jOcJj2gGqHvkpgHNmDuW9SyJjNYUicKSe1c+b6r4rqYfkkt0qZXvw5x7kQc6AZlYVygJMNZTgW0n8JUx9EA5rTqiU5b573yr3UlL12pjFGXwTNxiUdm5IXMCSMlqQinz5Y9ccCo5gHuwlnszYMDD/pujoa44awPH6RRPh6F5RhsAcuTPqs4XuRr/LOebgpbNejb6I4LUvZN0g+0y4rh8Rc17o8/",id);
                    annotation { "Feature Name" : "Transform 1" }
                    transform(context, id + "FYjAhPGXQ2J7jse_3", { "entities" : qUnion([UdKDuSLgPBdpru_query, mnBfLKSFsSAAPZ_query, WgNScpwpqCTPQM_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(19.1 * millimeter), 'expression' : "19.1 mm" }.value, "dz" : { 'value' : try(-8 * millimeter), 'expression' : "-8 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FYjAhPGXQ2J7jse_3(id));
        features.FsVlG6v5fdLvvDL_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFsVlG6v5fdLvvDL_3 = { "c21gOw6gA7pp" : [0.0, 0.013083467593854847, 0.0, 1.0, -0.013083467593854847, 0.013083467593854847], "o8TehERjxyKr" : [-0.012986653723034002, 0.0, -1.0, 0.0, -0.012986653723034002, 0.012986653723034002] };
                    {
                    }
                    var kSwNFVSOFqpqfh_query;
                    kSwNFVSOFqpqfh_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 19" }
                    var sketch = newSketch(context, id + "FsVlG6v5fdLvvDL_3", { "sketchPlane" : qUnion([kSwNFVSOFqpqfh_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                    skLineSegment(sketch, "c21gOw6gA7pp", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "o8TehERjxyKr", { "construction" : false, "index" : "2" });
                    {
                        var bfeDdwxEzDWbQG_query;
                        bfeDdwxEzDWbQG_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "c21gOw6gA7pp.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "c21gOw6gA7pp.start", "externalSecond" : qUnion([bfeDdwxEzDWbQG_query]) });
                    }
                    {
                        skConstraint(sketch, "c21gOw6gA7pp.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "c21gOw6gA7pp" });
                    }
                    {
                        skConstraint(sketch, "o8TehERjxyKr.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "o8TehERjxyKr.start", "localSecond" : "c21gOw6gA7pp.start" });
                    }
                    {
                        skConstraint(sketch, "o8TehERjxyKr.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "o8TehERjxyKr" });
                    }
                    skSetInitialGuess(sketch, initialGuessFsVlG6v5fdLvvDL_3);
                    skSolve(sketch);
                }
            };
        try(features.FsVlG6v5fdLvvDL_3(id));
        features.F8Ec0GGXqo16dpU_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF8Ec0GGXqo16dpU_3 = { "OdNqHHnDYCZA" : [0.0, 0.01278503106551977, 0.0, 1.0, -0.01278503106551977, 0.01278503106551977] };
                    {
                    }
                    var jUhVyXozIOgRnf_query;
                    jUhVyXozIOgRnf_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 20" }
                    var sketch = newSketch(context, id + "F8Ec0GGXqo16dpU_3", { "sketchPlane" : qUnion([jUhVyXozIOgRnf_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                    skLineSegment(sketch, "OdNqHHnDYCZA", { "construction" : false, "index" : "1" });
                    {
                        var RRWpAQuOAoadEB_query;
                        RRWpAQuOAoadEB_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "OdNqHHnDYCZA.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "OdNqHHnDYCZA.start", "externalSecond" : qUnion([RRWpAQuOAoadEB_query]) });
                    }
                    {
                        skConstraint(sketch, "OdNqHHnDYCZA.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "OdNqHHnDYCZA" });
                    }
                    skSetInitialGuess(sketch, initialGuessF8Ec0GGXqo16dpU_3);
                    skSolve(sketch);
                }
            };
        try(features.F8Ec0GGXqo16dpU_3(id));
        features.F0p2IdvnFkr1JKM_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var pITaDhiuzPtunD_query;
                    pITaDhiuzPtunD_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    var EULaJMAEXewmTk_query;
                    EULaJMAEXewmTk_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    var PwecceZPexEyhL_query;
                    PwecceZPexEyhL_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx15WT3yiBKtYBM6HU5MIFFjlWAI09pfX5CZXjrjcffb/V5PgQdvndC3rUctG7hs2aWUh44ZqeqIGeZbW/s/kt0aQS0HUoJXOPFfiwjtUBKhJMzpApSWB1mzc+u74bQnZiBqI81t+AoYoL+BuoCiFaIlHGVrlB6XcwgJ8jOcJj2gGqHvkpgHNmDuW9SyJjNYUicKSe1c+b6r4rqYfkkt0qZXvw5x7kQc6AZlYVygJMNZTgW0n8JUx9EA5rTqiU5b573yr3UlL12pjFGXwTNxiUdm5IXMCSMlqQinz5Y9ccCo5gHuwlnszYMDD/pujoa44awPH6RRPh6F5RhsAcuTPqs4XuRr/LOebgpbNejb6I4LUvZN0g+0y4rh8Rc17o8/",id);
                    var jgATEnIIrWqyQJ_query;
                    jgATEnIIrWqyQJ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FsVlG6v5fdLvvDL_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$c21gOw6gA7pp",id);
                    annotation { "Feature Name" : "Transform 2" }
                    transform(context, id + "F0p2IdvnFkr1JKM_3", { "entities" : qUnion([pITaDhiuzPtunD_query, EULaJMAEXewmTk_query, PwecceZPexEyhL_query]), "transformType" : TransformType.ROTATION, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([jgATEnIIrWqyQJ_query]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(180 * degree), 'expression' : "180 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.F0p2IdvnFkr1JKM_3(id));
        features.FLukohUGaCGHFTy_3 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SBKjFaKIUhRuvl_query;
                    SBKjFaKIUhRuvl_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx2DQPXII9q0FWySqfXEBBM1VQlCHOu/N8hML53xuPvtfq+nOIDPs2qu84AhD6RuxbHU27Ow2lSpsCJCc+8/wq+1YmgEOSUzkkUfRYoXOEtxlqzYBEyjt7oShzbyk6EjFqAqq+21+4oF4L+B+YDTGWYl7HRrTdMvx5BQHHGSZw4wtWrukkTGHhAZIYbQIITpfuFV3vRiv5b124YXw4tuVF479VMX504kgb1jnrwWOOOEr5iCdq/setcbIJKtHVGYSTmvYlRxNimNtebYeaY+DWhIX+iYClrSNZXsGXmDEVhTP8B9OKiNfXAQgOtmZ6mfhC58nKer/igp+2ATmNJTvh216YV9/xAcFUNT41/bnKWipWuSLfGCF93jDdphjr4=",id);
                    var JyyERMAbxnCCbY_query;
                    JyyERMAbxnCCbY_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx3Dw+qRR1RsBbuh43hiAomaVglCaPXfF2Sml8543P12v9eT78J7K+vb2mXEAqEafs7VoeVG6TLkhntkbf1H0lslGbEhwWgRxd5bFtINjUMaBzs2A12rgyr5qfGcYNwRc5ClUebWf/kc6N/AHKDhgrIcjqoxuh6WUwiQemmUxB2gK1nfJSPhWxAJjzBCRhOYMzsMsLQvYt8WyzIb/6haJlWnfunj3IkEsFeaBsuMxmmU7piE5kua4jgYiAQrOqLPtf1ReJeyUOc218boc+8ZHXRxgi84RY45FijYM7FGNhhdPcAdOMm9eXDgQtfN0aATTLrwfhLuhqMgH4LNYB5f/VXzvdqu6BbJIiO6oldTt0Ji3jXJtnSTZv3jLzEijx8=",id);
                    var zncTmscPiVlylC_query;
                    zncTmscPiVlylC_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx15WT3yiBKtYBM6HU5MIFFjlWAI09pfX5CZXjrjcffb/V5PgQdvndC3rUctG7hs2aWUh44ZqeqIGeZbW/s/kt0aQS0HUoJXOPFfiwjtUBKhJMzpApSWB1mzc+u74bQnZiBqI81t+AoYoL+BuoCiFaIlHGVrlB6XcwgJ8jOcJj2gGqHvkpgHNmDuW9SyJjNYUicKSe1c+b6r4rqYfkkt0qZXvw5x7kQc6AZlYVygJMNZTgW0n8JUx9EA5rTqiU5b573yr3UlL12pjFGXwTNxiUdm5IXMCSMlqQinz5Y9ccCo5gHuwlnszYMDD/pujoa44awPH6RRPh6F5RhsAcuTPqs4XuRr/LOebgpbNejb6I4LUvZN0g+0y4rh8Rc17o8/",id);
                    var zyhZwGHyAkmCcB_query;
                    zyhZwGHyAkmCcB_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F8Ec0GGXqo16dpU_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$OdNqHHnDYCZA",id);
                    var JyCbJmNSaxwlfD_query;
                    JyCbJmNSaxwlfD_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F8Ec0GGXqo16dpU_3wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$OdNqHHnDYCZA",id);
                    annotation { "Feature Name" : "Transform 3" }
                    transform(context, id + "FLukohUGaCGHFTy_3", { "entities" : qUnion([SBKjFaKIUhRuvl_query, JyyERMAbxnCCbY_query, zncTmscPiVlylC_query]), "transformType" : TransformType.ROTATION, "oppositeDirectionEntity" : false, "transformLine" : qUnion([zyhZwGHyAkmCcB_query]), "transformAxis" : qUnion([JyCbJmNSaxwlfD_query]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(90 * degree), 'expression' : "90 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FLukohUGaCGHFTy_3(id));
        return context;
    }, millimeter, {});
