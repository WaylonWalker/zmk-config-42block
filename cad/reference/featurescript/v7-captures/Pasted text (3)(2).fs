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
        features.F7Aw2etK0mjfhsO_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var tmSHHiFFDfEcWM_query;
                    tmSHHiFFDfEcWM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "tip-top" }
                    cPlane(context, id + "F7Aw2etK0mjfhsO_1", { "entities" : qUnion([tmSHHiFFDfEcWM_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(5.65 * millimeter), 'expression' : "5.65 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.F7Aw2etK0mjfhsO_1(id));
        features.FJQMXANGNAKaLfp_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var xMYlAaIxrHUtIC_query;
                    xMYlAaIxrHUtIC_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "stem-top" }
                    cPlane(context, id + "FJQMXANGNAKaLfp_1", { "entities" : qUnion([xMYlAaIxrHUtIC_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(3.3 * millimeter), 'expression' : "3.3 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FJQMXANGNAKaLfp_1(id));
        features.Fjal5IafwnIYaPE_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var PSARqcSzuJacTj_query;
                    PSARqcSzuJacTj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "cap-bottom" }
                    cPlane(context, id + "Fjal5IafwnIYaPE_1", { "entities" : qUnion([PSARqcSzuJacTj_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : true, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fjal5IafwnIYaPE_1(id));
        features.FqeO4JJSyhmHQxo_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFqeO4JJSyhmHQxo_1 = { "WoXwjSRc1l35.bottom" : [-1.5203915065217438E-18, 0.009000000000000003, -1.0, 0.0, -0.005000000000000003, 0.004999999999999999], "WoXwjSRc1l35.top" : [0.0, -0.009000000000000003, -1.0, 0.0, -0.005000000000000002, 0.004999999999999999], "WoXwjSRc1l35.left" : [0.009000000000000001, -0.006430827055735636, 1.8369701987210297E-16, -1.0, -0.011430827055735636, -0.001430827055735634], "WoXwjSRc1l35.right" : [-0.009, -0.004430827055735637, 1.8369701987210297E-16, -1.0, -0.009430827055735638, 5.69172944264367E-4], "WoXwjSRc1l35.middle" : [0.0, 0.0], "AEnis6ZT5kl5.0.visualSharp" : [-0.008999999999999998, -0.009000000000000003], "AEnis6ZT5kl5.0.filletArc" : [-0.004999999999999999, -0.005000000000000003, 1.0, -2.465190328815662E-32, 0.004, -1.0, -3.141592653589793, -1.5707963267948966], "aBxY09Z9OPOF.0.visualSharp" : [-0.009000000000000003, 0.008999999999999994], "aBxY09Z9OPOF.0.filletArc" : [-0.005000000000000001, 0.005000000000000001, 1.0, 0.0, 0.004, -1.0, -4.71238898038469, -3.141592653589793], "L2cTVFMIFOaj.0.visualSharp" : [0.008999999999999998, 0.009000000000000003], "L2cTVFMIFOaj.0.filletArc" : [0.005000000000000001, 0.004999999999999999, 1.0, 0.0, 0.004, -1.0, 2.1684043449710099E-16, 1.5707963267948966], "YWrzIVu95mYe.0.visualSharp" : [0.009000000000000003, -0.009000000000000001], "YWrzIVu95mYe.0.filletArc" : [0.005000000000000002, -0.005000000000000003, 1.0, 0.0, 0.004, -1.0, -1.5707963267948966, 2.1684043449710084E-16], "AEnis6ZT5kl5.0.tangentA" : [-1.5707963267948966], "AEnis6ZT5kl5.0.tangentB" : [-3.141592653589793], "aBxY09Z9OPOF.0.tangentA" : [-3.141592653589793], "aBxY09Z9OPOF.0.tangentB" : [1.5707963267948966], "L2cTVFMIFOaj.0.tangentA" : [1.5707963267948966], "L2cTVFMIFOaj.0.tangentB" : [2.1684043449710089E-16], "YWrzIVu95mYe.0.tangentA" : [2.1684043449710094E-16], "YWrzIVu95mYe.0.tangentB" : [-1.5707963267948966] };
                    {
                    }
                    var mvNWxGoxnIDWAr_query;
                    mvNWxGoxnIDWAr_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$Fjal5IafwnIYaPE_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FqeO4JJSyhmHQxo_1", { "sketchPlane" : qUnion([mvNWxGoxnIDWAr_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "WoXwjSRc1l35.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "WoXwjSRc1l35.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "WoXwjSRc1l35.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "WoXwjSRc1l35.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "WoXwjSRc1l35.middle", { "construction" : true, "index" : "1" });
                    skPoint(sketch, "AEnis6ZT5kl5.0.visualSharp", { "construction" : false, "index" : "2" });
                    skArc(sketch, "AEnis6ZT5kl5.0.filletArc", { "construction" : false, "index" : "1" });
                    skPoint(sketch, "aBxY09Z9OPOF.0.visualSharp", { "construction" : false, "index" : "3" });
                    skArc(sketch, "aBxY09Z9OPOF.0.filletArc", { "construction" : false, "index" : "2" });
                    skPoint(sketch, "L2cTVFMIFOaj.0.visualSharp", { "construction" : false, "index" : "4" });
                    skArc(sketch, "L2cTVFMIFOaj.0.filletArc", { "construction" : false, "index" : "3" });
                    skPoint(sketch, "YWrzIVu95mYe.0.visualSharp", { "construction" : false, "index" : "5" });
                    skArc(sketch, "YWrzIVu95mYe.0.filletArc", { "construction" : false, "index" : "4" });
                    {
                        skConstraint(sketch, "WoXwjSRc1l35.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "WoXwjSRc1l35.middle", "localEntity1" : "YWrzIVu95mYe.0.visualSharp", "localEntity2" : "aBxY09Z9OPOF.0.visualSharp" });
                    }
                    {
                        skConstraint(sketch, "WoXwjSRc1l35.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "WoXwjSRc1l35.middle", "localEntity1" : "AEnis6ZT5kl5.0.visualSharp", "localEntity2" : "L2cTVFMIFOaj.0.visualSharp" });
                    }
                    {
                        skConstraint(sketch, "WoXwjSRc1l35.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "WoXwjSRc1l35.top", "localSecond" : "WoXwjSRc1l35.left" });
                    }
                    {
                        skConstraint(sketch, "WoXwjSRc1l35.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "WoXwjSRc1l35.bottom", "localSecond" : "WoXwjSRc1l35.top" });
                    }
                    {
                        skConstraint(sketch, "WoXwjSRc1l35.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "WoXwjSRc1l35.left", "localSecond" : "WoXwjSRc1l35.right" });
                    }
                    {
                        skConstraint(sketch, "WoXwjSRc1l35.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "WoXwjSRc1l35.top" });
                    }
                    {
                        var nnEJVPvuMtdSrE_query;
                        nnEJVPvuMtdSrE_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "WoXwjSRc1l35.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "WoXwjSRc1l35.middle", "externalSecond" : qUnion([nnEJVPvuMtdSrE_query]) });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "AEnis6ZT5kl5.0.visualSharp", "localSecond" : "WoXwjSRc1l35.right", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "AEnis6ZT5kl5.0.visualSharp", "localSecond" : "WoXwjSRc1l35.top", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "AEnis6ZT5kl5.0.filletArc.start", "localSecond" : "WoXwjSRc1l35.right.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "AEnis6ZT5kl5.0.filletArc.end", "localSecond" : "WoXwjSRc1l35.top.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "1", "name" : "", "localFirst" : "WoXwjSRc1l35.top", "localSecond" : "AEnis6ZT5kl5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "2", "name" : "", "localFirst" : "WoXwjSRc1l35.right", "localSecond" : "AEnis6ZT5kl5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "AEnis6ZT5kl5.0.radius", { "constraintType" : ConstraintType.RADIUS, "index" : "1", "name" : "", "localFirst" : "AEnis6ZT5kl5.0.filletArc", "length" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "radiusDisplay" : RadiusDisplay.RADIAL, "labelRatio" : 0.01500000000000002, "labelAngle" : -2.356194490192337 * radian, "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "aBxY09Z9OPOF.0.visualSharp", "localSecond" : "WoXwjSRc1l35.bottom", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "aBxY09Z9OPOF.0.visualSharp", "localSecond" : "WoXwjSRc1l35.right", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "aBxY09Z9OPOF.0.filletArc.start", "localSecond" : "WoXwjSRc1l35.bottom.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "aBxY09Z9OPOF.0.filletArc.end", "localSecond" : "WoXwjSRc1l35.right.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "3", "name" : "", "localFirst" : "WoXwjSRc1l35.right", "localSecond" : "aBxY09Z9OPOF.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "4", "name" : "", "localFirst" : "WoXwjSRc1l35.bottom", "localSecond" : "aBxY09Z9OPOF.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "aBxY09Z9OPOF.0.equal", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "aBxY09Z9OPOF.0.filletArc", "localSecond" : "AEnis6ZT5kl5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.visualSharp.lengthB.0", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "L2cTVFMIFOaj.0.visualSharp", "localSecond" : "YWrzIVu95mYe.0.visualSharp", "direction" : DimensionDirection.MINIMUM, "labelRatio" : 0.7143295879368546, "labelDistance" : -0.008151292800903319 * meter, "length" : { 'value' : try(18 * millimeter), 'expression' : "18 mm" }.value, "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "L2cTVFMIFOaj.0.visualSharp", "localSecond" : "WoXwjSRc1l35.left", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "L2cTVFMIFOaj.0.visualSharp", "localSecond" : "WoXwjSRc1l35.bottom", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "L2cTVFMIFOaj.0.filletArc.start", "localSecond" : "WoXwjSRc1l35.left.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "L2cTVFMIFOaj.0.filletArc.end", "localSecond" : "WoXwjSRc1l35.bottom.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "5", "name" : "", "localFirst" : "WoXwjSRc1l35.bottom", "localSecond" : "L2cTVFMIFOaj.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "6", "name" : "", "localFirst" : "WoXwjSRc1l35.left", "localSecond" : "L2cTVFMIFOaj.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "L2cTVFMIFOaj.0.equal", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "L2cTVFMIFOaj.0.filletArc", "localSecond" : "AEnis6ZT5kl5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "14", "name" : "", "localFirst" : "YWrzIVu95mYe.0.visualSharp", "localSecond" : "WoXwjSRc1l35.top", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "15", "name" : "", "localFirst" : "YWrzIVu95mYe.0.visualSharp", "localSecond" : "WoXwjSRc1l35.left", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "16", "name" : "", "localFirst" : "YWrzIVu95mYe.0.filletArc.start", "localSecond" : "WoXwjSRc1l35.top.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "17", "name" : "", "localFirst" : "YWrzIVu95mYe.0.filletArc.end", "localSecond" : "WoXwjSRc1l35.left.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "7", "name" : "", "localFirst" : "WoXwjSRc1l35.left", "localSecond" : "YWrzIVu95mYe.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "8", "name" : "", "localFirst" : "WoXwjSRc1l35.top", "localSecond" : "YWrzIVu95mYe.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "YWrzIVu95mYe.0.equal", { "constraintType" : ConstraintType.EQUAL, "index" : "3", "name" : "", "localFirst" : "YWrzIVu95mYe.0.filletArc", "localSecond" : "AEnis6ZT5kl5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "gmA9d9KyhF2N", { "constraintType" : ConstraintType.EQUAL, "index" : "4", "name" : "", "localFirst" : "WoXwjSRc1l35.bottom", "localSecond" : "WoXwjSRc1l35.left" });
                    }
                    skSetInitialGuess(sketch, initialGuessFqeO4JJSyhmHQxo_1);
                    skSolve(sketch);
                }
            };
        try(features.FqeO4JJSyhmHQxo_1(id));
        features.F3ddL7r2EnQruZi_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF3ddL7r2EnQruZi_1 = { "rzdtEZQKNnrK.bottom" : [-8.578011752354942E-4, 0.00725, 1.0, 0.0, -3.92198824764506E-4, 0.0021078011752354944], "rzdtEZQKNnrK.top" : [0.0, -0.00725, 1.0, 0.0, -0.0012500000000000002, 0.0012499999999999994], "rzdtEZQKNnrK.left" : [-0.007250000000000001, -0.0047500000000000025, -1.8369701987210297E-16, -1.0, -0.006000000000000003, -0.0035000000000000035], "rzdtEZQKNnrK.right" : [0.00725, 0.0047499999999999895, -1.8369701987210297E-16, -1.0, 0.0034999999999999905, 0.005999999999999991], "rzdtEZQKNnrK.middle" : [0.0, 0.0], "p0SUZCgdWz6t.0.visualSharp" : [-0.007250000000000002, -0.0072499999999999995], "p0SUZCgdWz6t.0.filletArc" : [-0.0012500000000000002, -0.0012500000000000002, 1.0, -1.8369701987210297E-16, 0.006, -1.0, -3.141592653589793, -1.5707963267948963], "oHtUbBauPjDm.0.visualSharp" : [-0.007249999999999999, 0.00725], "oHtUbBauPjDm.0.filletArc" : [-0.0012500000000000002, 0.0012499999999999994, 1.0, -1.8369701987210294E-16, 0.006, -1.0, -4.71238898038469, -3.141592653589793], "S8Jn0kH0hzLz.0.visualSharp" : [0.007250000000000001, 0.00725], "S8Jn0kH0hzLz.0.filletArc" : [0.0012500000000000002, 0.0012500000000000002, 1.0, 2.465190328815662E-32, 0.006, -1.0, -2.1684043449710094E-16, 1.5707963267948966], "t4d1RftaIqy5.0.visualSharp" : [0.007249999999999998, -0.00725], "t4d1RftaIqy5.0.filletArc" : [0.0012499999999999994, -0.0012500000000000002, 1.0, -1.8369701987210297E-16, 0.006, -1.0, -1.5707963267948963, 2.9966577911855537E-18], "p0SUZCgdWz6t.0.tangentA" : [-3.141592653589793], "p0SUZCgdWz6t.0.tangentB" : [-1.5707963267948963], "oHtUbBauPjDm.0.tangentA" : [-3.141592653589793], "oHtUbBauPjDm.0.tangentB" : [1.5707963267948968], "S8Jn0kH0hzLz.0.tangentA" : [1.5707963267948966], "S8Jn0kH0hzLz.0.tangentB" : [-1.8070036208091744E-16], "t4d1RftaIqy5.0.tangentA" : [2.9966577911855537E-18], "t4d1RftaIqy5.0.tangentB" : [-1.5707963267948963] };
                    {
                    }
                    var hdxwlvUondICOj_query;
                    hdxwlvUondICOj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$F7Aw2etK0mjfhsO_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "F3ddL7r2EnQruZi_1", { "sketchPlane" : qUnion([hdxwlvUondICOj_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "rzdtEZQKNnrK.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "rzdtEZQKNnrK.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "rzdtEZQKNnrK.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "rzdtEZQKNnrK.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "rzdtEZQKNnrK.middle", { "construction" : true, "index" : "1" });
                    skPoint(sketch, "p0SUZCgdWz6t.0.visualSharp", { "construction" : false, "index" : "2" });
                    skArc(sketch, "p0SUZCgdWz6t.0.filletArc", { "construction" : false, "index" : "1" });
                    skPoint(sketch, "oHtUbBauPjDm.0.visualSharp", { "construction" : false, "index" : "3" });
                    skArc(sketch, "oHtUbBauPjDm.0.filletArc", { "construction" : false, "index" : "2" });
                    skPoint(sketch, "S8Jn0kH0hzLz.0.visualSharp", { "construction" : false, "index" : "4" });
                    skArc(sketch, "S8Jn0kH0hzLz.0.filletArc", { "construction" : false, "index" : "3" });
                    skPoint(sketch, "t4d1RftaIqy5.0.visualSharp", { "construction" : false, "index" : "5" });
                    skArc(sketch, "t4d1RftaIqy5.0.filletArc", { "construction" : false, "index" : "4" });
                    {
                        skConstraint(sketch, "rzdtEZQKNnrK.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "rzdtEZQKNnrK.middle", "localEntity1" : "p0SUZCgdWz6t.0.visualSharp", "localEntity2" : "S8Jn0kH0hzLz.0.visualSharp" });
                    }
                    {
                        skConstraint(sketch, "rzdtEZQKNnrK.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "rzdtEZQKNnrK.middle", "localEntity1" : "t4d1RftaIqy5.0.visualSharp", "localEntity2" : "oHtUbBauPjDm.0.visualSharp" });
                    }
                    {
                        skConstraint(sketch, "rzdtEZQKNnrK.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "rzdtEZQKNnrK.top", "localSecond" : "rzdtEZQKNnrK.left" });
                    }
                    {
                        skConstraint(sketch, "rzdtEZQKNnrK.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "rzdtEZQKNnrK.bottom", "localSecond" : "rzdtEZQKNnrK.top" });
                    }
                    {
                        skConstraint(sketch, "rzdtEZQKNnrK.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "rzdtEZQKNnrK.left", "localSecond" : "rzdtEZQKNnrK.right" });
                    }
                    {
                        skConstraint(sketch, "rzdtEZQKNnrK.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "rzdtEZQKNnrK.top" });
                    }
                    {
                        var DbdMfkkroCsEOj_query;
                        DbdMfkkroCsEOj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "rzdtEZQKNnrK.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "rzdtEZQKNnrK.middle", "externalSecond" : qUnion([DbdMfkkroCsEOj_query]) });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "p0SUZCgdWz6t.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.top", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "p0SUZCgdWz6t.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.left", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "p0SUZCgdWz6t.0.filletArc.start", "localSecond" : "rzdtEZQKNnrK.left.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "p0SUZCgdWz6t.0.filletArc.end", "localSecond" : "rzdtEZQKNnrK.top.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "1", "name" : "", "localFirst" : "rzdtEZQKNnrK.left", "localSecond" : "p0SUZCgdWz6t.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "2", "name" : "", "localFirst" : "rzdtEZQKNnrK.top", "localSecond" : "p0SUZCgdWz6t.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "p0SUZCgdWz6t.0.radius", { "constraintType" : ConstraintType.RADIUS, "index" : "1", "name" : "", "localFirst" : "p0SUZCgdWz6t.0.filletArc", "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "radiusDisplay" : RadiusDisplay.RADIAL, "labelRatio" : 0.014999999999999836, "labelAngle" : -2.356194490192349 * radian, "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "oHtUbBauPjDm.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.bottom", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "oHtUbBauPjDm.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.left", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "oHtUbBauPjDm.0.filletArc.start", "localSecond" : "rzdtEZQKNnrK.bottom.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "oHtUbBauPjDm.0.filletArc.end", "localSecond" : "rzdtEZQKNnrK.left.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "3", "name" : "", "localFirst" : "rzdtEZQKNnrK.left", "localSecond" : "oHtUbBauPjDm.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "4", "name" : "", "localFirst" : "rzdtEZQKNnrK.bottom", "localSecond" : "oHtUbBauPjDm.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "oHtUbBauPjDm.0.equal", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "oHtUbBauPjDm.0.filletArc", "localSecond" : "p0SUZCgdWz6t.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.visualSharp.lengthB.0", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "S8Jn0kH0hzLz.0.visualSharp", "localSecond" : "t4d1RftaIqy5.0.visualSharp", "direction" : DimensionDirection.MINIMUM, "labelRatio" : 0.5785280254408057, "labelDistance" : -0.006736368872225284 * meter, "length" : { 'value' : try(14.5 * millimeter), 'expression' : "14.5 mm" }.value, "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "S8Jn0kH0hzLz.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.right", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "S8Jn0kH0hzLz.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.bottom", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "S8Jn0kH0hzLz.0.filletArc.start", "localSecond" : "rzdtEZQKNnrK.right.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "S8Jn0kH0hzLz.0.filletArc.end", "localSecond" : "rzdtEZQKNnrK.bottom.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "5", "name" : "", "localFirst" : "rzdtEZQKNnrK.bottom", "localSecond" : "S8Jn0kH0hzLz.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "6", "name" : "", "localFirst" : "rzdtEZQKNnrK.right", "localSecond" : "S8Jn0kH0hzLz.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "S8Jn0kH0hzLz.0.equal", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "S8Jn0kH0hzLz.0.filletArc", "localSecond" : "p0SUZCgdWz6t.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "14", "name" : "", "localFirst" : "t4d1RftaIqy5.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.top", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "15", "name" : "", "localFirst" : "t4d1RftaIqy5.0.visualSharp", "localSecond" : "rzdtEZQKNnrK.right", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "16", "name" : "", "localFirst" : "t4d1RftaIqy5.0.filletArc.start", "localSecond" : "rzdtEZQKNnrK.top.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "17", "name" : "", "localFirst" : "t4d1RftaIqy5.0.filletArc.end", "localSecond" : "rzdtEZQKNnrK.right.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "7", "name" : "", "localFirst" : "rzdtEZQKNnrK.right", "localSecond" : "t4d1RftaIqy5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "8", "name" : "", "localFirst" : "rzdtEZQKNnrK.top", "localSecond" : "t4d1RftaIqy5.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "t4d1RftaIqy5.0.equal", { "constraintType" : ConstraintType.EQUAL, "index" : "3", "name" : "", "localFirst" : "t4d1RftaIqy5.0.filletArc", "localSecond" : "p0SUZCgdWz6t.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "O396RN6yrOdT", { "constraintType" : ConstraintType.EQUAL, "index" : "4", "name" : "", "localFirst" : "rzdtEZQKNnrK.right", "localSecond" : "rzdtEZQKNnrK.bottom" });
                    }
                    skSetInitialGuess(sketch, initialGuessF3ddL7r2EnQruZi_1);
                    skSolve(sketch);
                }
            };
        try(features.F3ddL7r2EnQruZi_1(id));
        features.FMBaN4HnsN4uW7Q_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var KhoIQyByOhjkQg_query;
                    KhoIQyByOhjkQg_query=qCompressed(1.0,"&217$eJyNkE1zgjAQhv/M9qjT8CF6REDFVtENM60nB0gqacVgiLX8+0btOO3Yg5dMsk+ed7N5GLqwPHDVzlxKLGCiyapcbA6ZFnIXZjrzycy6JWlbc9qHNFkkz8l4ZbZ8p4UWvPEd3woeTVoOjCvxydlIyepcyS6X2pM8zCC6HqgDUTiOjFKKRkvV/sQHGPlpnMwNkDVX584xG1oQM59QQro9GO154kyntC2ryfJLrslRKJ7UdAD701TnIAb0KUqDyTqap3G6ohyaD66L8vKAmNHCBL3I1+M7xYJsbTeXWssKXeyhh30cBIVp12FdD0RVK7HTWFAP4tkC43kaksvA6JzXq4Q5FsiQ0w6xuzZoWf9ixDKQ2GHnHtmBLX/TtzaS7A7bBSU25b+6UQLPfP7ID6K/7Bu2h6ax",id);
                    var GplbAiULtEvmQZ_query;
                    GplbAiULtEvmQZ_query=qCompressed(1.0,"&217$eJyNkMtywiAUhl/mdKlTcjG6jAnajJoosNGNQwJVps2lBNtJn74YHacdu3DDwPn4/sPhaerD5iR1t/IpckColpe5Opy4UXUVc8NDtHLuCesaScfAsnW2zOZbu5WVUUbJNvRCJ3q2aTkIqdWnFDNdl32FXy51Z3nKAd8O1AMcz7FVjqo1te6u8RHBIUuy1IK6kbrvnIipA4kIEUVoOIKZK8Qy0A6uNvq0U3v0pbTMGjqBj/NUfZAAusAsetnjlCVsSyW0b9IUx8sDEkELG6S/hcG7zSKt9CKvjalL4pMRCciYTKLCthuIYQCqbLSqDCloAMlqTZKUxQN0mZh4/XqzSE4KIoikA+QOXTB184shx0Lkxo+4HrzLV3MvE8QfsH3Q6nD8V7dKFNjPn4UR/st+AMz9pt8=",id);
                    var hAIZvQIeLjSMWc_query;
                    hAIZvQIeLjSMWc_query=qCompressed(1.0,"&20c$eJx1kctygkAQRX+ms4wFCESXPEYzpYL2EBNW1CBTOooOwvjg74NSlU3KZXefvrcfb74Dq4uo24XDTAsK2fBjLrcXrqU6hVxzz1xY/ytJWwlmDiFGOqWRN89CsiRRSKIgZWNQtdzKEy8bzw2MTpiDOGmp20eXz4H8BcwGEk4Jy2EnG63qPjmCAImX0DjqCqoS9dOSFr4FtPBMZpoDFyZuW9620mKzg4uNyoybrEVcde7nxzpPoQLYjCTBZ0aihCYpE9AchN7s+gFowTaAVItyzip0OT5mRRsddPEDR8gxxw12UOd2daQ/OVShMQvsXGmtji/gd3M4GIJW1SsxOMd7jGoSOJdUvYSWjh63dpmk48X0JVSu6TXM1/fV2nDRDtzumn4cpj0X5P2lxjC5/RTVcHTdiy/Ldk6ZoSpy1/WlEJh3r2HfZJlkj8Zf7Tuokg==",id);
                    annotation { "Feature Name" : "Loft 1" }
                    loft(context, id + "FMBaN4HnsN4uW7Q_1", { "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "sheetProfilesArray" : [{ "sheetProfileEntities" : qUnion([KhoIQyByOhjkQg_query]) }, { "sheetProfileEntities" : qUnion([GplbAiULtEvmQZ_query]) }], "wireProfilesArray" : [], "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startCondition" : LoftEndDerivativeType.NORMAL_TO_PROFILE, "adjacentFacesStart" : qUnion([]), "startMagnitude" : { 'value' : try(1), 'expression' : "1" }.value, "endCondition" : LoftEndDerivativeType.DEFAULT, "adjacentFacesEnd" : qUnion([]), "endMagnitude" : { 'value' : try(1), 'expression' : "1" }.value, "trimProfiles" : false, "addGuides" : false, "guidesArray" : [], "trimGuidesByProfiles" : true, "addSections" : false, "spine" : qUnion([]), "sectionCount" : { 'value' : try(roundWithinTolerance(5)), 'expression' : "5" }.value, "matchConnections" : false, "connections" : [], "makePeriodic" : false, "showIsocurves" : false, "curveCount" : { 'value' : try(roundWithinTolerance(10)), 'expression' : "10" }.value, "trimEnds" : true, "defaultScope" : false, "booleanScope" : qUnion([hAIZvQIeLjSMWc_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FMBaN4HnsN4uW7Q_1(id));
        features.Fi7qqTenY587F53_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFi7qqTenY587F53_1 = {};
                    {
                    }
                    var ygKFsYTcVjVcXM_query;
                    ygKFsYTcVjVcXM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "Fi7qqTenY587F53_1", { "sketchPlane" : qUnion([ygKFsYTcVjVcXM_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skSetInitialGuess(sketch, initialGuessFi7qqTenY587F53_1);
                    skSolve(sketch);
                }
            };
        try(features.Fi7qqTenY587F53_1(id));
        features.FKdzVqB54KbTxUE_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFKdzVqB54KbTxUE_1 = { "F9YjNPRyUeZs" : [6.123233995736776E-19, 0.0348, 1.0, 0.0, 0.03, -1.0, -1.5707963267948968, 1.5707963267948966], "nxqwjKUrIKr4" : [0.0, 0.0324, 0.0, 1.0, -0.0324, 0.0324], "YFTXuvWTDzKL" : [-1.5707963267948966] };
                    {
                    }
                    var ImwsUyAuOupnin_query;
                    ImwsUyAuOupnin_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FKdzVqB54KbTxUE_1", { "sketchPlane" : qUnion([ImwsUyAuOupnin_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skArc(sketch, "F9YjNPRyUeZs", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "nxqwjKUrIKr4", { "construction" : false, "index" : "1" });
                    {
                        var KuaSdeupECgfDz_query;
                        KuaSdeupECgfDz_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "F9YjNPRyUeZs.centerSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "F9YjNPRyUeZs.center", "externalSecond" : qUnion([KuaSdeupECgfDz_query]) });
                    }
                    {
                        var npmTmyKiAOIhnB_query;
                        npmTmyKiAOIhnB_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "YFTXuvWTDzKL", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([npmTmyKiAOIhnB_query]), "localSecond" : "F9YjNPRyUeZs", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.8 * millimeter), 'expression' : "4.8 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.527660618236636, "labelDistance" : 0.013827888295054436 * meter });
                    }
                    {
                        skConstraint(sketch, "uX2jlKqUvvLB", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "F9YjNPRyUeZs", "length" : { 'value' : try(60 * millimeter), 'expression' : "60 mm" }.value, "labelRatio" : 2.724044430799078, "labelAngle" : 0.17822478102329042 * radian });
                    }
                    {
                        var TSdrdghXRUPacv_query;
                        TSdrdghXRUPacv_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "nxqwjKUrIKr4.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "nxqwjKUrIKr4.start", "externalSecond" : qUnion([TSdrdghXRUPacv_query]) });
                    }
                    {
                        skConstraint(sketch, "nxqwjKUrIKr4.endSnap1", { "constraintType" : ConstraintType.VERTICAL, "index" : "2", "name" : "", "localFirst" : "nxqwjKUrIKr4" });
                    }
                    {
                        skConstraint(sketch, "xHLzWP2ShdGS.0.coinc1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "F9YjNPRyUeZs.start", "localSecond" : "nxqwjKUrIKr4", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "xHLzWP2ShdGS.0.coinc2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "F9YjNPRyUeZs.end", "localSecond" : "nxqwjKUrIKr4.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    skSetInitialGuess(sketch, initialGuessFKdzVqB54KbTxUE_1);
                    skSolve(sketch);
                }
            };
        try(features.FKdzVqB54KbTxUE_1(id));
        features.FfqE3FYvkHdkdIo_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFfqE3FYvkHdkdIo_1 = { "YkYzYvojY6vz" : [5.446547194311742E-18, 0.04240000000000001, 1.284563017526354E-16, 1.0, -0.04240000000000001, 0.0324], "Tt5QzelJ4Tzh" : [0.01573849356287241, 0.0, 1.0, 0.0, -0.01573849356287241, 0.0590615064371276] };
                    {
                    }
                    var ddWDuapQthkuJg_query;
                    ddWDuapQthkuJg_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FfqE3FYvkHdkdIo_1", { "sketchPlane" : qUnion([ddWDuapQthkuJg_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "YkYzYvojY6vz", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "Tt5QzelJ4Tzh", { "construction" : false, "index" : "2" });
                    {
                        var pWScmUNiKMXVbm_query;
                        pWScmUNiKMXVbm_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "YkYzYvojY6vz.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "YkYzYvojY6vz.start", "externalSecond" : qUnion([pWScmUNiKMXVbm_query]) });
                    }
                    {
                        var sSHGkHRwcxoKhI_query;
                        sSHGkHRwcxoKhI_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FKdzVqB54KbTxUE_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$F9YjNPRyUeZsend",id);
                        skConstraint(sketch, "YkYzYvojY6vz.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "YkYzYvojY6vz.end", "externalSecond" : qUnion([sSHGkHRwcxoKhI_query]) });
                    }
                    {
                        skConstraint(sketch, "Tt5QzelJ4Tzh.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "Tt5QzelJ4Tzh.start", "localSecond" : "YkYzYvojY6vz.start" });
                    }
                    {
                        skConstraint(sketch, "Tt5QzelJ4Tzh.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "Tt5QzelJ4Tzh" });
                    }
                    {
                        skConstraint(sketch, "WLCQN4Hiyllt", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "Tt5QzelJ4Tzh", "localSecond" : "YkYzYvojY6vz" });
                    }
                    skSetInitialGuess(sketch, initialGuessFfqE3FYvkHdkdIo_1);
                    skSolve(sketch);
                }
            };
        try(features.FfqE3FYvkHdkdIo_1(id));
        features.F20w6clxbp4ReLL_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vcpNDTFQcTCQgh_query;
                    vcpNDTFQcTCQgh_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS8$TOPOLOGYS8$entitiesA2A2C0M5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FKdzVqB54KbTxUE_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$F9YjNPRyUeZsR5R6R7R8R9CcA1S-d.7$imprintRcS7$IMPRINTD1A2C0M5R4C0M5R5R6R7R8R9RbRcRdReSc$nxqwjKUrIKr4R5R6R7R8R9R12RcR13D-1R5C7S4$FACER7R8R9R12RcR13",id);
                    var gQxaRTYWCsladw_query;
                    gQxaRTYWCsladw_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FKdzVqB54KbTxUE_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$nxqwjKUrIKr4",id);
                    var bcmXjcmeAahnCZ_query;
                    bcmXjcmeAahnCZ_query=qCompressed(1.0,"&20c$eJx1kctygkAQRX+ms4wFCESXPEYzpYL2EBNW1CBTOooOwvjg74NSlU3KZXefvrcfb74Dq4uo24XDTAsK2fBjLrcXrqU6hVxzz1xY/ytJWwlmDiFGOqWRN89CsiRRSKIgZWNQtdzKEy8bzw2MTpiDOGmp20eXz4H8BcwGEk4Jy2EnG63qPjmCAImX0DjqCqoS9dOSFr4FtPBMZpoDFyZuW9620mKzg4uNyoybrEVcde7nxzpPoQLYjCTBZ0aihCYpE9AchN7s+gFowTaAVItyzip0OT5mRRsddPEDR8gxxw12UOd2daQ/OVShMQvsXGmtji/gd3M4GIJW1SsxOMd7jGoSOJdUvYSWjh63dpmk48X0JVSu6TXM1/fV2nDRDtzumn4cpj0X5P2lxjC5/RTVcHTdiy/Ldk6ZoSpy1/WlEJh3r2HfZJlkj8Zf7Tuokg==",id);
                    annotation { "Feature Name" : "Revolve 1" }
                    revolve(context, id + "F20w6clxbp4ReLL_1", { "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "entities" : qUnion([vcpNDTFQcTCQgh_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "axis" : qUnion([gQxaRTYWCsladw_query]), "oppositeDirection" : true, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "angleBack" : { 'value' : try(330 * degree), 'expression' : "330 deg" }.value, "defaultScope" : true, "booleanScope" : qUnion([bcmXjcmeAahnCZ_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "endBound" : RevolveBoundingType.BLIND, "startBound" : RevolveBoundingType.BLIND, "fullRevolve" : true, "symmetric" : false, "hasStartBound" : false });
                }
            };
        try(features.F20w6clxbp4ReLL_1(id));
        features.FPftrfWf9ZfwiLO_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var HZJztzLnSUDRhX_query;
                    HZJztzLnSUDRhX_query=qCompressed(1.0,"&28f$eJyNUcGS2jAM/Rn1CINDQuAYEgPekgTkzGw5ZQwxi1sSZx3TLX9fh3R2Ot0e9uKR9fSepKcvywD2N2nu6YwTDyrVifqoXm7CKt0kwoqIpN5HpLi3kpMp5MjWLIu2ZUJ3NEtoFh/4ArRRL6oR1y4i8SQNcNKLIOFzKPJdvs3XBxfKxiqrZBf5kddX8SNU0qifsloZXT8yYii6992WAuj7h/tAkzV1lIvqrDZDcg4x0qhgeeYA3UrzGJVVSw9YFRFOyHgGq1eZ+09P/H6pN/tfuiRvysi8dVO/9jY8hCrgX2kRb0qaFaw4cAndD2lPl2EAVvGTE3rW396+czyR6zQ4amt1jSHOcYECj7F07UbncQiqbo1qLEoeAkt3yLIiIcPCOHu87ySsUOIZyYSPSDCegtXtXyDxHUqCZPQptg9XebYf6UhOn6EH4C54+S8/xDBeOP9XUUz/wUL0Fn3Krao6boWxxR8rBufTpcj8TdNl/u053JdEt1t97q1xh4t2Za/4G2IkzMc=",id);
                    annotation { "Feature Name" : "Shell 1" }
                    shell(context, id + "FPftrfWf9ZfwiLO_2", { "isHollow" : false, "entities" : qUnion([HZJztzLnSUDRhX_query]), "parts" : qUnion([]), "thickness" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "oppositeDirection" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FPftrfWf9ZfwiLO_2(id));
        features.FIkhLnryXo6TzdO_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var oIOUHuyWVwPCat_query;
                    oIOUHuyWVwPCat_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FKdzVqB54KbTxUE_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$F9YjNPRyUeZsR5C7S4$FACER7R8R9CcA1S11.9$F20w6clxbp4ReLL_1opRevolveRcSa$SWEPT_FACER5R14R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FIkhLnryXo6TzdO_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([oIOUHuyWVwPCat_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value });
                }
            };
        try(features.FIkhLnryXo6TzdO_1(id));
        features.F6ylwgi2SKk6Rso_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF6ylwgi2SKk6Rso_0 = { "RItelLSpR6aR" : [0.0, 0.0, 1.0, 0.0, 0.0027, -1.0], "v5iBFkpD0KC4.bottom" : [-5.614970960916331E-20, -7.1E-4, -1.0, 0.0, -0.0020499999999999997, -7.100000000000001E-4], "v5iBFkpD0KC4.top" : [1.2894057006699395E-20, 7.1E-4, -1.0, 0.0, -0.0020499999999999997, -7.1E-4], "v5iBFkpD0KC4.left" : [0.0020499999999999997, 1.0528796560507701E-4, 0.0, 1.0, -8.152879656050771E-4, 6.04712034394923E-4], "v5iBFkpD0KC4.right" : [-0.0020499999999999997, 1.0528796560507718E-4, 0.0, 1.0, -8.152879656050772E-4, 6.047120343949229E-4], "v5iBFkpD0KC4.middle" : [0.0, 0.0], "jMspW90eZM7u.bottom" : [2.1277389330145894E-19, 0.0020499999999999997, 1.0, 0.0, -7.100000000000002E-4, 7.099999999999998E-4], "jMspW90eZM7u.top" : [0.0, -0.0020499999999999997, 1.0, 0.0, -7.1E-4, 7.1E-4], "jMspW90eZM7u.left" : [-7.1E-4, -4.089681759260298E-4, 0.0, -1.0, -0.0024589681759260296, -0.00111896817592603], "jMspW90eZM7u.right" : [7.1E-4, -4.0896817592603004E-4, 0.0, -1.0, -0.0024589681759260296, -0.00111896817592603], "jMspW90eZM7u.middle" : [0.0, 0.0], "xCE2Tkg0eYQJ" : [-7.1E-4, -4.089681759260298E-4, 0.0, -1.0, 3.010318240739702E-4, 0.00164103182407397], "NKjZAzvuRfZl" : [-7.1E-4, -4.089681759260298E-4, 0.0, -1.0, -0.00111896817592603, 3.010318240739702E-4], "nA6SDPJan1uw" : [1.2894057006699395E-20, 7.1E-4, -1.0, 0.0, -7.1E-4, -7.1E-4], "qOjRNrEC5uYo" : [7.1E-4, -4.0896817592603004E-4, 0.0, -1.0, 3.0103182407397E-4, 0.0016410318240739697], "UedgT1Zz3jcr" : [-5.614970960916331E-20, -7.1E-4, -1.0, 0.0, -7.100000000000001E-4, 7.099999999999999E-4], "JEk1vO8CBAZ0" : [1.2894057006699395E-20, 7.1E-4, -1.0, 0.0, -7.1E-4, -7.1E-4], "89atmeg5O7mE" : [-7.1E-4, -4.089681759260298E-4, 0.0, -1.0, -0.00111896817592603, -0.00111896817592603], "P5t9y4lTY9MG" : [-5.614970960916331E-20, -7.1E-4, -1.0, 0.0, 7.099999999999999E-4, 0.0020499999999999997], "lVIvDbVxQV06" : [1.2894057006699395E-20, 7.1E-4, -1.0, 0.0, 7.1E-4, 0.0020499999999999997], "SEWM1OD2bGBA" : [1.2894057006699395E-20, 7.1E-4, -1.0, 0.0, -7.1E-4, 7.1E-4], "uvUPMbSp9m5u" : [-5.614970960916331E-20, -7.1E-4, -1.0, 0.0, -7.100000000000001E-4, -7.100000000000001E-4], "IyyjBzINjWtM" : [7.1E-4, -4.0896817592603004E-4, 0.0, -1.0, -0.00111896817592603, 3.0103182407397E-4] };
                    {
                    }
                    var qCJijvOthCFoYT_query;
                    qCJijvOthCFoYT_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "F6ylwgi2SKk6Rso_0", { "sketchPlane" : qUnion([qCJijvOthCFoYT_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "RItelLSpR6aR", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "v5iBFkpD0KC4.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "v5iBFkpD0KC4.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "v5iBFkpD0KC4.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "v5iBFkpD0KC4.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "v5iBFkpD0KC4.middle", { "construction" : true, "index" : "1" });
                    skLineSegment(sketch, "jMspW90eZM7u.bottom", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "jMspW90eZM7u.top", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "jMspW90eZM7u.left", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "jMspW90eZM7u.right", { "construction" : false, "index" : "8" });
                    skPoint(sketch, "jMspW90eZM7u.middle", { "construction" : true, "index" : "2" });
                    skLineSegment(sketch, "xCE2Tkg0eYQJ", { "construction" : false, "index" : "9" });
                    skLineSegment(sketch, "NKjZAzvuRfZl", { "construction" : true, "index" : "10" });
                    skLineSegment(sketch, "nA6SDPJan1uw", { "construction" : false, "index" : "11" });
                    skLineSegment(sketch, "qOjRNrEC5uYo", { "construction" : false, "index" : "12" });
                    skLineSegment(sketch, "UedgT1Zz3jcr", { "construction" : true, "index" : "13" });
                    skLineSegment(sketch, "JEk1vO8CBAZ0", { "construction" : false, "index" : "14" });
                    skLineSegment(sketch, "89atmeg5O7mE", { "construction" : false, "index" : "15" });
                    skLineSegment(sketch, "P5t9y4lTY9MG", { "construction" : false, "index" : "16" });
                    skLineSegment(sketch, "lVIvDbVxQV06", { "construction" : false, "index" : "17" });
                    skLineSegment(sketch, "SEWM1OD2bGBA", { "construction" : true, "index" : "18" });
                    skLineSegment(sketch, "uvUPMbSp9m5u", { "construction" : false, "index" : "19" });
                    skLineSegment(sketch, "IyyjBzINjWtM", { "construction" : true, "index" : "20" });
                    {
                        var wRIRiOSlPMvOyf_query;
                        wRIRiOSlPMvOyf_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "RItelLSpR6aR.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "RItelLSpR6aR.center", "externalSecond" : qUnion([wRIRiOSlPMvOyf_query]) });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "v5iBFkpD0KC4.middle", "localEntity1" : "v5iBFkpD0KC4.top.start", "localEntity2" : "P5t9y4lTY9MG.end" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "v5iBFkpD0KC4.middle", "localEntity1" : "lVIvDbVxQV06.end", "localEntity2" : "v5iBFkpD0KC4.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "v5iBFkpD0KC4.top", "localSecond" : "v5iBFkpD0KC4.left" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "v5iBFkpD0KC4.bottom", "localSecond" : "v5iBFkpD0KC4.top" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "v5iBFkpD0KC4.left", "localSecond" : "v5iBFkpD0KC4.right" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "v5iBFkpD0KC4.top" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "v5iBFkpD0KC4.bottom.start", "localSecond" : "v5iBFkpD0KC4.left.start" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "P5t9y4lTY9MG.end", "localSecond" : "v5iBFkpD0KC4.right.start" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "v5iBFkpD0KC4.top.start", "localSecond" : "v5iBFkpD0KC4.left.end" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "lVIvDbVxQV06.end", "localSecond" : "v5iBFkpD0KC4.right.end" });
                    }
                    {
                        skConstraint(sketch, "v5iBFkpD0KC4.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "v5iBFkpD0KC4.middle", "localSecond" : "RItelLSpR6aR.center" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "3", "name" : "", "localMidpoint" : "jMspW90eZM7u.middle", "localEntity1" : "jMspW90eZM7u.top.start", "localEntity2" : "jMspW90eZM7u.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "4", "name" : "", "localMidpoint" : "jMspW90eZM7u.middle", "localEntity1" : "jMspW90eZM7u.top.end", "localEntity2" : "jMspW90eZM7u.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "jMspW90eZM7u.top", "localSecond" : "jMspW90eZM7u.left" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "3", "name" : "", "localFirst" : "jMspW90eZM7u.bottom", "localSecond" : "jMspW90eZM7u.top" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "4", "name" : "", "localFirst" : "jMspW90eZM7u.left", "localSecond" : "jMspW90eZM7u.right" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "jMspW90eZM7u.top" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "jMspW90eZM7u.bottom.start", "localSecond" : "jMspW90eZM7u.left.start" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "jMspW90eZM7u.bottom.end", "localSecond" : "jMspW90eZM7u.right.start" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "jMspW90eZM7u.top.start", "localSecond" : "xCE2Tkg0eYQJ.end" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "jMspW90eZM7u.top.end", "localSecond" : "qOjRNrEC5uYo.end" });
                    }
                    {
                        skConstraint(sketch, "jMspW90eZM7u.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "jMspW90eZM7u.middle", "localSecond" : "v5iBFkpD0KC4.middle" });
                    }
                    {
                        skConstraint(sketch, "5XQ00Na8ZQkd", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "jMspW90eZM7u.top", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.42 * millimeter), 'expression' : "1.42 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 19.46521413076715, "labelDistance" : 0.007398981542377423 * meter });
                    }
                    {
                        skConstraint(sketch, "NSrrpToDBkS7", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "v5iBFkpD0KC4.left", "localSecond" : "jMspW90eZM7u.top" });
                    }
                    {
                        skConstraint(sketch, "rGsDLoI0QneZ", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "jMspW90eZM7u.top", "localSecond" : "jMspW90eZM7u.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.1 * millimeter), 'expression' : "4.1 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -0.8359441661164851, "labelDistance" : -0.009256285889542484 * meter });
                    }
                    {
                        skConstraint(sketch, "xCE2Tkg0eYQJ.snap1.snap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "xCE2Tkg0eYQJ.start", "localSecond" : "v5iBFkpD0KC4.bottom", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "xCE2Tkg0eYQJ.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "jMspW90eZM7u.left", "localSecond" : "xCE2Tkg0eYQJ", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "xCE2Tkg0eYQJ.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "14", "name" : "", "localFirst" : "NKjZAzvuRfZl.end", "localSecond" : "xCE2Tkg0eYQJ.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "NKjZAzvuRfZl.snap1.snap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "15", "name" : "", "localFirst" : "NKjZAzvuRfZl.start", "localSecond" : "v5iBFkpD0KC4.top", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "NKjZAzvuRfZl.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "16", "name" : "", "localFirst" : "jMspW90eZM7u.left", "localSecond" : "NKjZAzvuRfZl", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "NKjZAzvuRfZl.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "17", "name" : "", "localFirst" : "89atmeg5O7mE.end", "localSecond" : "NKjZAzvuRfZl.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "nA6SDPJan1uw.snap1.snap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "18", "name" : "", "localFirst" : "nA6SDPJan1uw.start", "localSecond" : "jMspW90eZM7u.right", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "nA6SDPJan1uw.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "19", "name" : "", "localFirst" : "v5iBFkpD0KC4.top", "localSecond" : "nA6SDPJan1uw", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "nA6SDPJan1uw.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "20", "name" : "", "localFirst" : "JEk1vO8CBAZ0.end", "localSecond" : "nA6SDPJan1uw.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "qOjRNrEC5uYo.snap1.snap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "21", "name" : "", "localFirst" : "qOjRNrEC5uYo.start", "localSecond" : "v5iBFkpD0KC4.bottom", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "qOjRNrEC5uYo.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "22", "name" : "", "localFirst" : "jMspW90eZM7u.right", "localSecond" : "qOjRNrEC5uYo", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "qOjRNrEC5uYo.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "23", "name" : "", "localFirst" : "IyyjBzINjWtM.end", "localSecond" : "qOjRNrEC5uYo.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "UedgT1Zz3jcr.ptCoi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "24", "name" : "", "localFirst" : "IyyjBzINjWtM.end", "localSecond" : "UedgT1Zz3jcr.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "UedgT1Zz3jcr.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "25", "name" : "", "localFirst" : "v5iBFkpD0KC4.bottom", "localSecond" : "UedgT1Zz3jcr", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "UedgT1Zz3jcr.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "26", "name" : "", "localFirst" : "uvUPMbSp9m5u.end", "localSecond" : "UedgT1Zz3jcr.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "JEk1vO8CBAZ0.snap1.snap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "27", "name" : "", "localFirst" : "JEk1vO8CBAZ0.start", "localSecond" : "jMspW90eZM7u.right", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "JEk1vO8CBAZ0.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "28", "name" : "", "localFirst" : "v5iBFkpD0KC4.top", "localSecond" : "JEk1vO8CBAZ0", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "JEk1vO8CBAZ0.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "29", "name" : "", "localFirst" : "v5iBFkpD0KC4.top.end", "localSecond" : "JEk1vO8CBAZ0.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "89atmeg5O7mE.ptCoi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "30", "name" : "", "localFirst" : "NKjZAzvuRfZl.start", "localSecond" : "89atmeg5O7mE.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "89atmeg5O7mE.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "31", "name" : "", "localFirst" : "jMspW90eZM7u.left", "localSecond" : "89atmeg5O7mE", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "89atmeg5O7mE.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "32", "name" : "", "localFirst" : "jMspW90eZM7u.left.end", "localSecond" : "89atmeg5O7mE.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "P5t9y4lTY9MG.ptCoi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "33", "name" : "", "localFirst" : "xCE2Tkg0eYQJ.start", "localSecond" : "P5t9y4lTY9MG.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "P5t9y4lTY9MG.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "34", "name" : "", "localFirst" : "UedgT1Zz3jcr", "localSecond" : "P5t9y4lTY9MG", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "P5t9y4lTY9MG.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "35", "name" : "", "localFirst" : "UedgT1Zz3jcr.end", "localSecond" : "P5t9y4lTY9MG.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "lVIvDbVxQV06.ptCoi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "36", "name" : "", "localFirst" : "jMspW90eZM7u.left.end", "localSecond" : "lVIvDbVxQV06.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "lVIvDbVxQV06.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "37", "name" : "", "localFirst" : "nA6SDPJan1uw", "localSecond" : "lVIvDbVxQV06", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "lVIvDbVxQV06.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "38", "name" : "", "localFirst" : "SEWM1OD2bGBA.end", "localSecond" : "lVIvDbVxQV06.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "SEWM1OD2bGBA.snap1.snap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "39", "name" : "", "localFirst" : "SEWM1OD2bGBA.start", "localSecond" : "jMspW90eZM7u.right", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "SEWM1OD2bGBA.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "40", "name" : "", "localFirst" : "nA6SDPJan1uw", "localSecond" : "SEWM1OD2bGBA", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "SEWM1OD2bGBA.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "41", "name" : "", "localFirst" : "nA6SDPJan1uw.end", "localSecond" : "SEWM1OD2bGBA.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "uvUPMbSp9m5u.ptCoi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "42", "name" : "", "localFirst" : "IyyjBzINjWtM.end", "localSecond" : "uvUPMbSp9m5u.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "uvUPMbSp9m5u.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "43", "name" : "", "localFirst" : "v5iBFkpD0KC4.bottom", "localSecond" : "uvUPMbSp9m5u", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "uvUPMbSp9m5u.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "44", "name" : "", "localFirst" : "v5iBFkpD0KC4.bottom.end", "localSecond" : "uvUPMbSp9m5u.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "IyyjBzINjWtM.ptCoi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "45", "name" : "", "localFirst" : "SEWM1OD2bGBA.start", "localSecond" : "IyyjBzINjWtM.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "IyyjBzINjWtM.segCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "46", "name" : "", "localFirst" : "jMspW90eZM7u.right", "localSecond" : "IyyjBzINjWtM", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "IyyjBzINjWtM.ptCoi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "47", "name" : "", "localFirst" : "jMspW90eZM7u.right.end", "localSecond" : "IyyjBzINjWtM.start", "sketchToolType" : SketchToolType.SPLIT });
                    }
                    {
                        skConstraint(sketch, "E4XZ7aHmhutt", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "UedgT1Zz3jcr", "localSecond" : "NKjZAzvuRfZl" });
                    }
                    {
                        skConstraint(sketch, "hHXgULWr4SzI", { "constraintType" : ConstraintType.EQUAL, "index" : "3", "name" : "", "localFirst" : "NKjZAzvuRfZl", "localSecond" : "SEWM1OD2bGBA" });
                    }
                    {
                        skConstraint(sketch, "yBFaGtCSnrzv", { "constraintType" : ConstraintType.EQUAL, "index" : "4", "name" : "", "localFirst" : "SEWM1OD2bGBA", "localSecond" : "IyyjBzINjWtM" });
                    }
                    {
                        skConstraint(sketch, "ZmrtGKEva7Z1", { "constraintType" : ConstraintType.EQUAL, "index" : "5", "name" : "", "localFirst" : "P5t9y4lTY9MG", "localSecond" : "xCE2Tkg0eYQJ" });
                    }
                    {
                        skConstraint(sketch, "8ORUrer0xZ19", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "RItelLSpR6aR", "length" : { 'value' : try(5.4 * millimeter), 'expression' : "5.4 mm" }.value, "labelRatio" : 2.1534627657022836, "labelAngle" : 1.2211606018216163 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessF6ylwgi2SKk6Rso_0);
                    skSolve(sketch);
                }
            };
        try(features.F6ylwgi2SKk6Rso_0(id));
        features.FwXdp38vjeU245n_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var UnWtgTGGfHumAY_query;
                    UnWtgTGGfHumAY_query = qSketchRegion(id + "F6ylwgi2SKk6Rso_0", true);
                    var JxnfgpydoLLVSr_query;
                    JxnfgpydoLLVSr_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FJQMXANGNAKaLfp_1planeOpS9$queryTypeS5$DUMMY",id);
                    var DEGmHZnUEOoHSf_query;
                    DEGmHZnUEOoHSf_query=qCompressed(1.0,"&3d7$eJylkl2PojAUhv/M2UuNRRC9RKjKqKAtievcEKB17K5SptSddX79Fl2N40yyJntDynn7nI/39NvQgeWBq+PcocgCJupsn4uXQ6aFLINMZx6aW5+V5FhxiroQk3AcRt4sDfACRwGO/DUdgFTiRZTZrvYsvzN3SKdJQhDtQxIv4lk8XpsjL7XQgteefb5Fc2BciV+cjZTcnyLZ+dKxqTbMAF9/qA04GGODbEWtpToH++AT7CVhHBlBVlydWg3Z0IKQeYgi1O7B6JXH9tMTPW73k+VvmaI3oXhcma5fGxtOiRjQKU78SYqjJEzWlEP9k+tie24gZLQwiVby+9sPSgq06zq51FruiUv6ZEAykvvclGtt2i6IfaVEqQmnLoTzBQmjJEB/bemdvleIMMLJhqAObSGn3QUtqxsR2UZFTtB6iLZhxzf6M05Q8QjugNng9kveJa4/MP6PPB9/1G5XTWziXBZ7X+pkjtlFC3Vg1GVs5ioLl0t1eBYpunRRGLkH6p1p/LycRqWa3rtrWeZKH/4xllVc57JsA+RwI3Y7l6EepNl/0Zsv6cIErcFd9OzxMA7WHz0z73c+zCJ7UtaRfVi5yxTJaiY3zQPLgK7wIkkb6g/R6Saj",id);
                    var YBpPpVKCWkxFYp_query;
                    YBpPpVKCWkxFYp_query=qCompressed(1.0,"&3d7$eJylkl2PojAUhv/M2UuNRRC9RKjKqKAtievcEKB17K5SptSddX79Fl2N40yyJntDynn7nI/39NvQgeWBq+PcocgCJupsn4uXQ6aFLINMZx6aW5+V5FhxiroQk3AcRt4sDfACRwGO/DUdgFTiRZTZrvYsvzN3SKdJQhDtQxIv4lk8XpsjL7XQgteefb5Fc2BciV+cjZTcnyLZ+dKxqTbMAF9/qA04GGODbEWtpToH++AT7CVhHBlBVlydWg3Z0IKQeYgi1O7B6JXH9tMTPW73k+VvmaI3oXhcma5fGxtOiRjQKU78SYqjJEzWlEP9k+tie24gZLQwiVby+9sPSgq06zq51FruiUv6ZEAykvvclGtt2i6IfaVEqQmnLoTzBQmjJEB/bemdvleIMMLJhqAObSGn3QUtqxsR2UZFTtB6iLZhxzf6M05Q8QjugNng9kveJa4/MP6PPB9/1G5XTWziXBZ7X+pkjtlFC3Vg1GVs5ioLl0t1eBYpunRRGLkH6p1p/LycRqWa3rtrWeZKH/4xllVc57JsA+RwI3Y7l6EepNl/0Zsv6cIErcFd9OzxMA7WHz0z73c+zCJ7UtaRfVi5yxTJaiY3zQPLgK7wIkkb6g/R6Saj",id);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "FwXdp38vjeU245n_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([UnWtgTGGfHumAY_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_BODY, "oppositeDirection" : false, "depth" : { 'value' : try(3.3 * millimeter), 'expression' : "3.3 mm" }.value, "endBoundEntityFace" : qUnion([JxnfgpydoLLVSr_query]), "endBoundEntityBody" : qUnion([DEGmHZnUEOoHSf_query]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([YBpPpVKCWkxFYp_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FwXdp38vjeU245n_0(id));
        features.F2s4UfLLlUQbi5s_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vkHTfPiJPyDmfj_query;
                    vkHTfPiJPyDmfj_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.4$jMspW90eZM7uleftC0M5R4R5R6R7R8RaRbRcRdSc$lVIvDbVxQV06R4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var wzJXNbzWgjdfjb_query;
                    wzJXNbzWgjdfjb_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xCE2Tkg0eYQJC0M5R4R5R6R7R8RaRbRcRdSc$P5t9y4lTY9MGR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var jlHYiyIQZbwLCZ_query;
                    jlHYiyIQZbwLCZ_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$v5iBFkpD0KC4bottomC0M5R4R5R6R7R8RaRbRcRdSc$qOjRNrEC5uYoR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var iMNjLweTvtptWf_query;
                    iMNjLweTvtptWf_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$v5iBFkpD0KC4topC0M5R4R5R6R7R8RaRbRcRdSc.5$jMspW90eZM7urightR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var RHlHMvVmuaXQed_query;
                    RHlHMvVmuaXQed_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$v5iBFkpD0KC4bottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var FpZyafVhIiWMNg_query;
                    FpZyafVhIiWMNg_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$v5iBFkpD0KC4topC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var bbSvXMvoWPkIwk_query;
                    bbSvXMvoWPkIwk_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$jMspW90eZM7ubottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var JEWODptuliSSMh_query;
                    JEWODptuliSSMh_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$jMspW90eZM7ubottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var JTsmYvbjfrmiPs_query;
                    JTsmYvbjfrmiPs_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$v5iBFkpD0KC4rightC0M5R4R5R6R7R8RaRbRcRdSc$lVIvDbVxQV06R4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var HkTFUvUUjIRTCC_query;
                    HkTFUvUUjIRTCC_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.5$v5iBFkpD0KC4rightC0M5R4R5R6R7R8RaRbRcRdSc$P5t9y4lTY9MGR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var EjDKrgELavcBRc_query;
                    EjDKrgELavcBRc_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$jMspW90eZM7utopC0M5R4R5R6R7R8RaRbRcRdSc$xCE2Tkg0eYQJR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    var knWbJbdRZyKTfA_query;
                    knWbJbdRZyKTfA_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F6ylwgi2SKk6Rso_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$jMspW90eZM7utopC0M5R4R5R6R7R8RaRbRcRdSc$qOjRNrEC5uYoR4R5R6R7R8CbA1S11.9$FwXdp38vjeU245n_0opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "F2s4UfLLlUQbi5s_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([vkHTfPiJPyDmfj_query, wzJXNbzWgjdfjb_query, jlHYiyIQZbwLCZ_query, iMNjLweTvtptWf_query, RHlHMvVmuaXQed_query, FpZyafVhIiWMNg_query, bbSvXMvoWPkIwk_query, JEWODptuliSSMh_query, JTsmYvbjfrmiPs_query, HkTFUvUUjIRTCC_query, EjDKrgELavcBRc_query, knWbJbdRZyKTfA_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.3 * millimeter), 'expression' : "0.3 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.3 * millimeter), 'expression' : "0.3 mm" }.value });
                }
            };
        try(features.F2s4UfLLlUQbi5s_2(id));
        features.F4xiM2x0RRtzNfE_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var IWPYNjHiVjRtnO_query;
                    IWPYNjHiVjRtnO_query=qCompressed(1.0,"&215$eJx1kEFzgjAQhf/M9tgOIKR6xBBsRkW7oU49MUEyGkVCIWr594U600vH4+5++97ue5oG8H5RTbckwvWg0K0853p/kVabKpJWhu7S+z9Ju1oJdwQr5DOehIssYmuWRCyhWzEB0+i9rmTZhoQ6y0BIUJXVthu2phLYXyF8YNGMiRwOurWmuTfHQJGFKV8l/cDUqvm15MXUA16ErnDdFwIx6crbXntifiLYmsy56Uat6t79a3jnV6gAMWcpfctYkvJ0KxS0J2V3h/sBvBA7QG5VuRA1EonDrehjgARfcYwSc9xhD/Vu10BP41MdOXPq58Zac34AP7ujlxFYUz8Sg6/VEZOG0eCyNQ+hdWAnnV+m28ly9hAqN/wa5Zvv941D0KekTzMOKRs48Qq6FVY2NsUxze+hTSC+fRb1aHw9qg/PD6rMMTX7ts2lUJgPsYfrbFD4AfbTq1k=",id);
                    annotation { "Feature Name" : "Fillet 5" }
                    fillet(context, id + "F4xiM2x0RRtzNfE_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([IWPYNjHiVjRtnO_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value });
                }
            };
        try(features.F4xiM2x0RRtzNfE_2(id));
        features.F91HOZeTu8v7zct_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var MHwbiyWVeBmEaa_query;
                    MHwbiyWVeBmEaa_query=qCompressed(1.0,"&227$eJxlkMFymzAQhl9me0zGwoDNEbBIGTvgrnBT58LISLaVEEQEjkOfvsLMdCbtTdqdb/9v91vkwY+LNMOjxw4gpFEfUiRGv4VOPLM14oBQHX87qNOF90o3K97zkDw6/3eKoZWMzCHH9CHNwk25oluarWgW71kA2qiTanjdheQ2mINsetUPIxVxoH8/zAW6eqDW5qy6XpupuIQYaVikeWYbupXmFpmKyIFUhIQRcu9Dsha/f75Hnrs+FJ87WpKrMjJvbfr7uOJtkAC2pkX8vaRZkRZ7JqF7lX11ngRSwSpIgv1LtsVhJ5879OKFNUrCmOIClxjE1ZS2gGR77M3x6Rg8H69qk5eObtlZ1jVWVjFPEkaLcuTGdZGMN0MH5+hOB0AP/a8T7yQk/lBfT8ph61cfO13OsEKB0jph2st6w1r0OVqUuF/ZAJLrL9HOlx8vcue4XlPOdEs/e3MR0vpwYE90O+n8E3xHqvuF5Q9a15I3uo2mh6UCSLOCIqNx8Qe6f7C/",id);
                    annotation { "Feature Name" : "Fillet 6" }
                    fillet(context, id + "F91HOZeTu8v7zct_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([MHwbiyWVeBmEaa_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.F91HOZeTu8v7zct_2(id));
        features.FBHMgXF8r9gh4se_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RFfwhTFinQiZWy_query;
                    RFfwhTFinQiZWy_query=qCompressed(1.0,"&370$eJylU9uO2jAQ/Rn3ERQHwuUxFwdcQgJ2WBVeIgebxQskwTHthq+vCRVatJVatQ+27Dk+Z45mxl88BywvQjVzh0IbcFmzUy5fL0zLsgiYZi6c25+RtKkEhT2QEDzBsRtlAVqgOECxv6ZjUCr5Kgt2rF3bt+YOsW4iBNIRSJNFEiWTtTmKQkstRe0O7q9oDrhQ8rvgoSpPbYTdHzW3bB4D6HGhfYCCCTKUvax1qe7BEfAJclOcxAYoK6Faq5h7NsDchRTC7gCEPc6jobJRsVSXjczgD6lEUhnX51sZWiEO6Ayl/jRDcYrTNRWgPgi93d8NYE63RkhduUab5Swu1CwvtS5PZEhGZEwYyX1h0nV23SGQp0rJQhNBhwDPFwTHadCBv+oyaPcHi3AiyI5Ai3ag0+0BXVYfQNg3KHSCvyL3wVHs9Gc2gds/0bdd2DUtnOpV7rHL4i04WTt5PArtqu0/CnZsyywI6OhrYR2m1v4aXf9TSvc5JDvN8LlxfitFhv7YjEno+ugZe9ZuO2UGowMtEM749eXsOf1Znr6vUAYfaUE4Xr/FC9KsxKY25B58Zo9AiA/7qFDNt3KQXnmSwbIK26qZzjPgReZzZDcvPwGvUQ+v",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "FBHMgXF8r9gh4se_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([RFfwhTFinQiZWy_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.FBHMgXF8r9gh4se_2(id));
        features.FBN6KivU6uWzWtQ_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VIdTtwJAIbOuBJ_query;
                    VIdTtwJAIbOuBJ_query=qCompressed(1.0,"&26d$eJyFkUFzgjAQhf/M9qhjUKwcEYONVWITphYvTIBQYtEgxLH21xfqTHvotB5ySN63b3fz7qY2PJ1kfVnZHFmQqUbsE/V6Ekbpw0wY4aKV9VsJL5XkaAiUkTkJ3GU8w2sczHDgRdwBXatXdRBl4068QWssQB6MMpeuaioAf1/4CPBsjnkChWqMrq+PE/AYdkNCg1bQlay/WpJsagHJXMQR6o/BP0o6Wiz4pdg/PL3rGJ1VLWnVdj9263wZZcAfceg9xDgISRhxCc2bNGlxHYBkPG2NNvrlvOMsReXQTrQxet/NzEbMZmN2zyZMsISlLOM9ZPWHYHT1jz6CUubmH8CG9m+Kv4i0j/oOuPigmvE2tN9Ke5CrspTGrdM/S3qoOxmI6Xs0cLYOXVP/Jry00vDZXxGfit1NONrUH+T55Nj7SP6AXnLN4h78dW7qfJM72/ysljS2dMULWZYsaQOkvs9xGHc5fwLNLcQJ",id);
                    var IrlQCeUcFpKFiC_query;
                    IrlQCeUcFpKFiC_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FqeO4JJSyhmHQxo_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$WoXwjSRc1l35topC0M5R4R5R6R7R8RaRbRcRdSc.1.9$AEnis6ZT5kl50filletArcC0M5R4R5R6R7R8RaRbRcRdSc.-16.-17$YWrzIVu95mYeR4R5R6R7S7$isStartTR8CbA1S11.6$FMBaN4HnsN4uW7Q_1opLoftRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "FBN6KivU6uWzWtQ_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([VIdTtwJAIbOuBJ_query, IrlQCeUcFpKFiC_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "nonCircularRadius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FBN6KivU6uWzWtQ_2(id));
        features.FQ8zd1M6dTQQXQW_2 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var jFaCCpFGQFMzGT_query;
                    jFaCCpFGQFMzGT_query=qCompressed(1.0,"&4d9$eJyFVNtyojAYfpnspQ7hoHIJGCoVQROsqzcMkFCxSBBjPTz9Rp3dbm2tF8xAvsN/ys8v2wCTHWuOI4OkgLKmeGfUbfjaUh1FnkEV0GKbrNPidZeIglf9RCQWHKlfkehYMwI1EGLvyQssP+6jMQr6KHDmxAS8KV6LKim3FlQuzglglSjE8SyzE4D+fRAdoP4Tkuksi63gzfWwBxyMrMgLAwnwmjWXmB61VeBRCxII2x3gblioPz+T43I9mBx4DPdFw8Jaht+ca7wYUUCGKHIGMQoiL5oTBrZvTGTLawIeJZk0mvHf+xXBGSw1I+VC8PU5Z2zgDu7iHjZxijNMMSMtqLU1IHj9A66DkuXiB4IBZHOW9xhZG7ZNYKGq2HYWkfFWGkpelCUTVpPdlbQglQ8DiX2YK+bCDMeh+5Dsq1n04o48N0xWD8nzWXPyXnamsZ6zz2Qnu86jxYCrUep3GxVVk2a3KGL4n40OmhMVaDEZBlUzvImnKn/7o/YktwN+xnsP8OQu/lFQrZDpwnmls1PndhTfsPlATFM72Y1X/du78Q2b9J4r5W2gLE/+6TFb6BTiXCTe5iiZTlduhGs56HN35W0f2UmgD6ptoO9m3UkMee3zXOBM7haZoXEUn1WXcJeVw/C8uFjFGtYteH9mQ3p62diGPkyjwxR9zAy45nwVjPFxyhZbKdX0z1oTuKqy72TlIa11zHz/nBFm77x8Z9JD695qWhptd6Us5bxkScVr+/oiK9CBE47nX/PrAneciyaf5eYi3xd+GKu8JktWlpeyoxmyhvH59/EH/Xp4mA==",id);
                    annotation { "Feature Name" : "Fillet 7" }
                    fillet(context, id + "FQ8zd1M6dTQQXQW_2", { "filletType" : FilletType.EDGE, "entities" : qUnion([jFaCCpFGQFMzGT_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "nonCircularRadius" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V3029_VERSION_BUMP });
                }
            };
        try(features.FQ8zd1M6dTQQXQW_2(id));
        return context;
    }, millimeter, {});
