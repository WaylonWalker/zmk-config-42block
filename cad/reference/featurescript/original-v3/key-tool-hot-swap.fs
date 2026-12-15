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
        features.FBNpUm7q8ZsOdq8_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFBNpUm7q8ZsOdq8_0 = { "i3iNPCRF0vdo" : [0.0, -0.005080027582040618, 0.0, -1.0, -0.07283002758204063, 0.0546699724179594], "NHIkJHKvMbn5" : [0.0193411205094145, -0.05975000000000001, 1.0, 3.0616169978683826E-16, -0.01934112050941449, -0.010841120509414486], "C1nfc2s9YulP" : [0.007000000000000002, 0.00485868383747655, -2.4492935982947064E-16, 1.0, 3.913161625234392E-4, 0.00514131616252345], "L6KiyHg8pq9p" : [0.04234309836950191, 0.010000000000000002, 1.0, 0.0, -0.03534309836950191, -0.034093098369501904], "xI8ymz5NSr9H" : [0.008250000000000004, 1.7249757640209234E-4, 0.0, 1.0, 0.009827502423597909, 0.011577502423597908], "AUSFsvQznAkL" : [0.008500000000000014, -0.0556092913930499, -2.4492935982947064E-16, 1.0, 0.045859291393049895, 0.05085929139304989], "t4ypVf9fK5PE" : [0.009389606762358414, -0.010680711749056106, -0.14834045293024417, 0.9889363528682976, 0.005997061117082752, 0.016108935325161094], "zj6Er9uTAI8V" : [0.02319510265757256, 0.011750000000000003, 1.0, 0.0, -0.014945102657572557, -0.013195102657572552], "DpPyW2E77Lqd" : [0.010000000000000007, 0.015507423369853932, -2.4492935982947064E-16, 1.0, -0.0037574233698539367, 0.00224257663014606], "pcmtO7LnR9Pf" : [0.014945102657572559, 0.06775, -1.0, -1.2246467991473532E-16, 0.004945102657572571, 0.014945102657572564], "fHZXOIHhZRuc" : [0.042338657012383804, 0.06775, 1.0, 0.0, -0.032338657012383816, 0.007661342987616199], "7rV4jPQI9auI" : [0.05, 0.0046823989436200995, 0.0, -1.0, -0.0630676010563799, 0.0644323989436201], "vBl9R40bMBsO" : [0.042338657012383804, -0.059750000000000004, -1.0, -1.2246467991473532E-16, -0.007661342987616199, 0.03383865701238379], "cQWjGEMyEZqB" : [0.013293319262714593, 0.01774999999999999, 1.0, 3.0616169978683826E-16, -0.0032933192627145856, -0.0032933192627145856], "GdJBHbuyoGJN" : [0.010000000000000005, 0.02336834425872287, -2.4492935982947064E-16, 1.0, -0.005618344258722877, 0.044381655741277136], "Jc3VYaj4NKWV" : [0.014122006061873837, -0.00975000000000001, 1.0, 0.0, -0.005622006061873833, -0.005622006061873833], "Z2RvcnFGDof0" : [0.00850000000000001, -0.03591863746883635, 1.2246467991473532E-16, -1.0, -0.02616863746883634, 0.023831362531163663] };
                    {
                    }
                    var vJimWXOKHoDsJP_query;
                    vJimWXOKHoDsJP_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$FrontplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 1" }
                    var sketch = newSketch(context, id + "FBNpUm7q8ZsOdq8_0", { "sketchPlane" : qUnion([vJimWXOKHoDsJP_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "i3iNPCRF0vdo", { "construction" : true, "index" : "1" });
                    skLineSegment(sketch, "NHIkJHKvMbn5", { "construction" : true, "index" : "2" });
                    skLineSegment(sketch, "C1nfc2s9YulP", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "L6KiyHg8pq9p", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "xI8ymz5NSr9H", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "AUSFsvQznAkL", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "t4ypVf9fK5PE", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "zj6Er9uTAI8V", { "construction" : false, "index" : "8" });
                    skLineSegment(sketch, "DpPyW2E77Lqd", { "construction" : false, "index" : "9" });
                    skLineSegment(sketch, "pcmtO7LnR9Pf", { "construction" : true, "index" : "10" });
                    skLineSegment(sketch, "fHZXOIHhZRuc", { "construction" : false, "index" : "11" });
                    skLineSegment(sketch, "7rV4jPQI9auI", { "construction" : false, "index" : "12" });
                    skLineSegment(sketch, "vBl9R40bMBsO", { "construction" : false, "index" : "13" });
                    skLineSegment(sketch, "cQWjGEMyEZqB", { "construction" : false, "index" : "14" });
                    skLineSegment(sketch, "GdJBHbuyoGJN", { "construction" : false, "index" : "15" });
                    skLineSegment(sketch, "Jc3VYaj4NKWV", { "construction" : false, "index" : "16" });
                    skLineSegment(sketch, "Z2RvcnFGDof0", { "construction" : false, "index" : "17" });
                    {
                        var mWLfvXDvNQBkMj_query;
                        mWLfvXDvNQBkMj_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "i3iNPCRF0vdo.startSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "i3iNPCRF0vdo.start", "externalSecond" : qUnion([mWLfvXDvNQBkMj_query]) });
                    }
                    {
                        skConstraint(sketch, "i3iNPCRF0vdo.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "2", "name" : "", "localFirst" : "i3iNPCRF0vdo" });
                    }
                    {
                        skConstraint(sketch, "NHIkJHKvMbn5.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "NHIkJHKvMbn5.start", "localSecond" : "i3iNPCRF0vdo.end" });
                    }
                    {
                        skConstraint(sketch, "NHIkJHKvMbn5.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "NHIkJHKvMbn5", "localSecond" : "i3iNPCRF0vdo" });
                    }
                    {
                        skConstraint(sketch, "C1nfc2s9YulP.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "3", "name" : "", "localFirst" : "C1nfc2s9YulP" });
                    }
                    {
                        skConstraint(sketch, "L6KiyHg8pq9p.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "L6KiyHg8pq9p.start", "localSecond" : "C1nfc2s9YulP.end" });
                    }
                    {
                        skConstraint(sketch, "L6KiyHg8pq9p.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "L6KiyHg8pq9p" });
                    }
                    {
                        skConstraint(sketch, "xI8ymz5NSr9H.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "xI8ymz5NSr9H.start", "localSecond" : "L6KiyHg8pq9p.end" });
                    }
                    {
                        skConstraint(sketch, "xI8ymz5NSr9H.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "4", "name" : "", "localFirst" : "xI8ymz5NSr9H" });
                    }
                    {
                        skConstraint(sketch, "dML2ujgfpHbT", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "i3iNPCRF0vdo", "localSecond" : "C1nfc2s9YulP", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(14 / 2 * millimeter), 'expression' : "14/2 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.47280586619681503, "labelDistance" : 0.013101726013646292 * meter });
                    }
                    {
                        skConstraint(sketch, "AUSFsvQznAkL.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "5", "name" : "", "localFirst" : "AUSFsvQznAkL" });
                    }
                    {
                        skConstraint(sketch, "t4ypVf9fK5PE.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "t4ypVf9fK5PE.start", "localSecond" : "AUSFsvQznAkL.end" });
                    }
                    {
                        skConstraint(sketch, "t4ypVf9fK5PE.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "t4ypVf9fK5PE.end", "localSecond" : "C1nfc2s9YulP.start" });
                    }
                    {
                        skConstraint(sketch, "Lt6NknmkR2iV", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "localFirst" : "C1nfc2s9YulP.start", "localSecond" : "AUSFsvQznAkL.end", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "alignment" : DimensionAlignment.ANTI_ALIGNED, "labelRatio" : 0.4473922154400021, "labelDistance" : 0.025729102086646187 * meter });
                    }
                    {
                        skConstraint(sketch, "AWBQO7VKT0Aj", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "C1nfc2s9YulP", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.75 * millimeter), 'expression' : "4.75 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5884552758925323, "labelDistance" : 0.00875610902881685 * meter });
                    }
                    {
                        skConstraint(sketch, "b5AG8oPcg17W", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "xI8ymz5NSr9H", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(1.75 * millimeter), 'expression' : "1.75 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.48405467097579397, "labelDistance" : 0.010294861663999125 * meter });
                    }
                    {
                        skConstraint(sketch, "zj6Er9uTAI8V.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "zj6Er9uTAI8V.start", "localSecond" : "xI8ymz5NSr9H.end" });
                    }
                    {
                        skConstraint(sketch, "zj6Er9uTAI8V.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "zj6Er9uTAI8V" });
                    }
                    {
                        skConstraint(sketch, "DpPyW2E77Lqd.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "DpPyW2E77Lqd.start", "localSecond" : "zj6Er9uTAI8V.end" });
                    }
                    {
                        skConstraint(sketch, "DpPyW2E77Lqd.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "6", "name" : "", "localFirst" : "DpPyW2E77Lqd" });
                    }
                    {
                        skConstraint(sketch, "pcmtO7LnR9Pf.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "3", "name" : "", "localFirst" : "pcmtO7LnR9Pf" });
                    }
                    {
                        var pCCcJsKhBmRGvT_query;
                        pCCcJsKhBmRGvT_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "pcmtO7LnR9Pf.endSnap1", { "constraintType" : ConstraintType.VERTICAL, "index" : "7", "name" : "", "localFirst" : "pcmtO7LnR9Pf.end", "externalSecond" : qUnion([pCCcJsKhBmRGvT_query]) });
                    }
                    {
                        skConstraint(sketch, "4q8KGTLtyhxy", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "i3iNPCRF0vdo.start", "localSecond" : "pcmtO7LnR9Pf.end" });
                    }
                    {
                        skConstraint(sketch, "udsNAliPbfGx", { "constraintType" : ConstraintType.LENGTH, "index" : "3", "name" : "", "localFirst" : "pcmtO7LnR9Pf", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3838270914795242, "labelDistance" : 0.005205211028461143 * meter });
                    }
                    {
                        var brevRzmkNVJpow_query;
                        brevRzmkNVJpow_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "iVMpOPjWoTdc", { "constraintType" : ConstraintType.DISTANCE, "index" : "3", "name" : "", "externalFirst" : qUnion([brevRzmkNVJpow_query]), "localSecond" : "L6KiyHg8pq9p", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.7051683341749845, "labelDistance" : 0.03664538526535034 * meter });
                    }
                    {
                        skConstraint(sketch, "zVvZeOLvXGWA", { "constraintType" : ConstraintType.LENGTH, "index" : "4", "name" : "", "localFirst" : "NHIkJHKvMbn5", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(8.5 * millimeter), 'expression' : "8.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6266713184839044, "labelDistance" : 0.006486104711890217 * meter });
                    }
                    {
                        skConstraint(sketch, "x5CkXnbnU5Ah", { "constraintType" : ConstraintType.DISTANCE, "index" : "4", "name" : "", "localFirst" : "xI8ymz5NSr9H", "localSecond" : "i3iNPCRF0vdo", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(16.5 / 2 * millimeter), 'expression' : "16.5/2 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.4968964143187828, "labelDistance" : -0.011268508383366349 * meter });
                    }
                    {
                        skConstraint(sketch, "fHZXOIHhZRuc.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "fHZXOIHhZRuc.start", "localSecond" : "pcmtO7LnR9Pf.start" });
                    }
                    {
                        skConstraint(sketch, "fHZXOIHhZRuc.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "4", "name" : "", "localFirst" : "fHZXOIHhZRuc" });
                    }
                    {
                        skConstraint(sketch, "7rV4jPQI9auI.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "7rV4jPQI9auI.start", "localSecond" : "fHZXOIHhZRuc.end" });
                    }
                    {
                        skConstraint(sketch, "7rV4jPQI9auI.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "8", "name" : "", "localFirst" : "7rV4jPQI9auI" });
                    }
                    {
                        skConstraint(sketch, "vBl9R40bMBsO.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "vBl9R40bMBsO.start", "localSecond" : "7rV4jPQI9auI.end" });
                    }
                    {
                        skConstraint(sketch, "WF3xxWO9fuqf", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "5", "name" : "", "localFirst" : "vBl9R40bMBsO" });
                    }
                    {
                        var OIWyVmvNuTeHCS_query;
                        OIWyVmvNuTeHCS_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "sWKYUmsx8VNH", { "constraintType" : ConstraintType.DISTANCE, "index" : "5", "name" : "", "externalFirst" : qUnion([OIWyVmvNuTeHCS_query]), "localSecond" : "7rV4jPQI9auI", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(50 * millimeter), 'expression' : "50 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5168203095691748, "labelDistance" : 0.040923937886953345 * meter });
                    }
                    {
                        skConstraint(sketch, "cQWjGEMyEZqB.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "cQWjGEMyEZqB", "localSecond" : "i3iNPCRF0vdo" });
                    }
                    {
                        skConstraint(sketch, "GdJBHbuyoGJN.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "GdJBHbuyoGJN.start", "localSecond" : "cQWjGEMyEZqB.end" });
                    }
                    {
                        skConstraint(sketch, "GdJBHbuyoGJN.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "9", "name" : "", "localFirst" : "GdJBHbuyoGJN" });
                    }
                    {
                        skConstraint(sketch, "GdJBHbuyoGJN.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "GdJBHbuyoGJN.end", "localSecond" : "fHZXOIHhZRuc" });
                    }
                    {
                        skConstraint(sketch, "kGyPvtnL6xXL", { "constraintType" : ConstraintType.DISTANCE, "index" : "6", "name" : "", "localFirst" : "GdJBHbuyoGJN", "localSecond" : "i3iNPCRF0vdo", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.5572911105496061, "labelDistance" : -0.03333647346875758 * meter });
                    }
                    {
                        skConstraint(sketch, "tHvI7W6Cxizw.0.orphanCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "14", "name" : "", "localFirst" : "DpPyW2E77Lqd", "localSecond" : "pcmtO7LnR9Pf.start", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "tHvI7W6Cxizw.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "15", "name" : "", "localFirst" : "cQWjGEMyEZqB.start", "localSecond" : "DpPyW2E77Lqd.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "a57jRollYK0I", { "constraintType" : ConstraintType.DISTANCE, "index" : "7", "name" : "", "localFirst" : "L6KiyHg8pq9p", "localSecond" : "cQWjGEMyEZqB", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7.75 * millimeter), 'expression' : "7.75 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 1.934769682773038, "labelDistance" : 0.01914254747638591 * meter });
                    }
                    {
                        skConstraint(sketch, "HOc9B7MDJ5Ms", { "constraintType" : ConstraintType.LENGTH, "index" : "5", "name" : "", "localFirst" : "GdJBHbuyoGJN", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(50 * millimeter), 'expression' : "50 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4347080638661148, "labelDistance" : 0.05500204790027841 * meter });
                    }
                    {
                        skConstraint(sketch, "Jc3VYaj4NKWV.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "6", "name" : "", "localFirst" : "Jc3VYaj4NKWV" });
                    }
                    {
                        skConstraint(sketch, "Z2RvcnFGDof0.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "16", "name" : "", "localFirst" : "Z2RvcnFGDof0.start", "localSecond" : "Jc3VYaj4NKWV.end" });
                    }
                    {
                        skConstraint(sketch, "Z2RvcnFGDof0.endSnap1", { "constraintType" : ConstraintType.VERTICAL, "index" : "10", "name" : "", "localFirst" : "Z2RvcnFGDof0" });
                    }
                    {
                        skConstraint(sketch, "ckHF9qVbmEth.0.orphanCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "17", "name" : "", "localFirst" : "vBl9R40bMBsO", "localSecond" : "NHIkJHKvMbn5.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "ckHF9qVbmEth.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "18", "name" : "", "localFirst" : "Z2RvcnFGDof0.end", "localSecond" : "vBl9R40bMBsO.end", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "woEGev3ud0rD.0.trimCoi", { "constraintType" : ConstraintType.COINCIDENT, "index" : "19", "name" : "", "localFirst" : "Jc3VYaj4NKWV.start", "localSecond" : "AUSFsvQznAkL.start", "sketchToolType" : SketchToolType.TRIM });
                    }
                    {
                        skConstraint(sketch, "KXjl47wZQKgR", { "constraintType" : ConstraintType.COINCIDENT, "index" : "20", "name" : "", "localFirst" : "vBl9R40bMBsO.end", "localSecond" : "NHIkJHKvMbn5.end" });
                    }
                    {
                        skConstraint(sketch, "2shKjwuTnN9W", { "constraintType" : ConstraintType.DISTANCE, "index" : "8", "name" : "", "localFirst" : "AUSFsvQznAkL", "localSecond" : "i3iNPCRF0vdo", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(8.5 * millimeter), 'expression' : "8.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.6326026749515328, "labelDistance" : 3.5840215157623145E-5 * meter });
                    }
                    {
                        skConstraint(sketch, "mGKyGMtjFaEX", { "constraintType" : ConstraintType.DISTANCE, "index" : "9", "name" : "", "localFirst" : "Z2RvcnFGDof0", "localSecond" : "i3iNPCRF0vdo", "direction" : DimensionDirection.MINIMUM, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.6654068650812907, "labelDistance" : 0.0038368071214966593 * meter, "driven" : true });
                    }
                    {
                        skConstraint(sketch, "woGP02LIDy1U", { "constraintType" : ConstraintType.LENGTH, "index" : "6", "name" : "", "localFirst" : "AUSFsvQznAkL", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5329476232773047, "labelDistance" : -0.020522330559213153 * meter });
                    }
                    {
                        skConstraint(sketch, "KlBKAxSlP1Tt", { "constraintType" : ConstraintType.LENGTH, "index" : "7", "name" : "", "localFirst" : "Z2RvcnFGDof0", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(50 * millimeter), 'expression' : "50 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.44715249286524583, "labelDistance" : -0.01670473671443435 * meter });
                    }
                    {
                        skConstraint(sketch, "hbTlAVQu3fQC", { "constraintType" : ConstraintType.DISTANCE, "index" : "10", "name" : "", "localFirst" : "DpPyW2E77Lqd", "localSecond" : "i3iNPCRF0vdo", "direction" : DimensionDirection.MINIMUM, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : -0.6832531746578647, "labelDistance" : -0.0134336879682311 * meter, "driven" : true });
                    }
                    skSetInitialGuess(sketch, initialGuessFBNpUm7q8ZsOdq8_0);
                    skSolve(sketch);
                }
            };
        try(features.FBNpUm7q8ZsOdq8_0(id));
        features.FwvqdfAxyvvSiJB_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFwvqdfAxyvvSiJB_0 = { "QFovy6bK8UNR.bottom" : [1.929205768860197E-18, -0.029999999999999992, -1.0, -1.224646799147353E-16, -0.02999999999999999, 0.029999999999999995], "QFovy6bK8UNR.top" : [-4.422538168386081E-19, 0.029999999999999992, -1.0, -1.224646799147353E-16, -0.029999999999999992, 0.029999999999999992], "QFovy6bK8UNR.left" : [0.029999999999999992, -0.0036112764688277744, 6.123233995736765E-17, 1.0, -0.02638872353117221, 0.03361127646882777], "QFovy6bK8UNR.right" : [-0.029999999999999992, -0.00361127646882777, 6.123233995736765E-17, 1.0, -0.026388723531172227, 0.03361127646882776], "QFovy6bK8UNR.middle" : [0.0, 0.0] };
                    {
                    }
                    var SDipbiSKCYhJSM_query;
                    SDipbiSKCYhJSM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S3.7$TopplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 2" }
                    var sketch = newSketch(context, id + "FwvqdfAxyvvSiJB_0", { "sketchPlane" : qUnion([SDipbiSKCYhJSM_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                    skLineSegment(sketch, "QFovy6bK8UNR.bottom", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "QFovy6bK8UNR.top", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "QFovy6bK8UNR.left", { "construction" : false, "index" : "0" });
                    skLineSegment(sketch, "QFovy6bK8UNR.right", { "construction" : false, "index" : "0" });
                    skPoint(sketch, "QFovy6bK8UNR.middle", { "construction" : true, "index" : "0" });
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "QFovy6bK8UNR.middle", "localEntity1" : "QFovy6bK8UNR.top.start", "localEntity2" : "QFovy6bK8UNR.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "0", "name" : "", "localMidpoint" : "QFovy6bK8UNR.middle", "localEntity1" : "QFovy6bK8UNR.top.end", "localEntity2" : "QFovy6bK8UNR.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.top", "localSecond" : "QFovy6bK8UNR.left" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.bottom", "localSecond" : "QFovy6bK8UNR.top" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.left", "localSecond" : "QFovy6bK8UNR.right" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.top" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.bottom.start", "localSecond" : "QFovy6bK8UNR.left.start" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.bottom.end", "localSecond" : "QFovy6bK8UNR.right.start" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.top.start", "localSecond" : "QFovy6bK8UNR.left.end" });
                    }
                    {
                        skConstraint(sketch, "QFovy6bK8UNR.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.top.end", "localSecond" : "QFovy6bK8UNR.right.end" });
                    }
                    {
                        var qlmFanPkKCmJvR_query;
                        qlmFanPkKCmJvR_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "QFovy6bK8UNR.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.middle", "externalSecond" : qUnion([qlmFanPkKCmJvR_query]) });
                    }
                    {
                        skConstraint(sketch, "1KC9Iw4Ego3a", { "constraintType" : ConstraintType.LENGTH, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(60 * millimeter), 'expression' : "60 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.1710718254277991, "labelDistance" : -0.021592771815641353 * meter });
                    }
                    {
                        skConstraint(sketch, "Ng9LhXxGYxri", { "constraintType" : ConstraintType.EQUAL, "index" : "0", "name" : "", "localFirst" : "QFovy6bK8UNR.bottom", "localSecond" : "QFovy6bK8UNR.left" });
                    }
                    skSetInitialGuess(sketch, initialGuessFwvqdfAxyvvSiJB_0);
                    skSolve(sketch);
                }
            };
        try(features.FwvqdfAxyvvSiJB_0(id));
        features.Fx9E9rn4mGohvNL_0 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var LtotitGHDsGXjY_query;
                    LtotitGHDsGXjY_query=qCompressed(1.0,"&217$eJyNkM1ygjAURl/mdqljEESX/ARLrWATunDlAImaaTEYIpa3b8SO045duMkk9+R8NzdPvgNvJ666pUORBUw0eVWI3SnXQh7CXOceWlr3JOtqTqeQpav0NZ2vzZYftNCCN57tWcHIpBXAuBItZ5GSVV/Jr5e6i+zngG8HagMO59goe9Foqbqf+IBgL4vTxABZc9V3jplvQcw8RBEaTiA6t0e29b66tqXixd+MzkLxtKYzOF6m6oMY0AXOgucNTrI4W1MOzQfX5f76gJjR0gS9RbLtJsVi+p6QQmotK+KQCXHJlMyC0rQbsKELoqqVOGhSUhfi5YrESRYO0HViYvfrzSIFKQkjnA7QeDgGLetfDFkGonH4iGvDJ9/qe5mg/AHbASV2+391owSu+fzIC/Bf9g1SLqcp",id);
                    annotation { "Feature Name" : "Extrude 1" }
                    extrude(context, id + "Fx9E9rn4mGohvNL_0", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.NEW, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([LtotitGHDsGXjY_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(30 * millimeter), 'expression' : "30 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fx9E9rn4mGohvNL_0(id));
        features.FKN7UVAxyuWh4OM_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var fXyRqhIrxQGprj_query;
                    fXyRqhIrxQGprj_query = qSketchRegion(id + "FBNpUm7q8ZsOdq8_0", true);
                    var wGrgFeOfSMskdR_query;
                    wGrgFeOfSMskdR_query = qConstructionFilter(qBodyType(qCreatedBy(id + "FwvqdfAxyvvSiJB_0", EntityType.EDGE), BodyType.WIRE), ConstructionObject.NO);
                    var hiEBTOCNEpwXEG_query;
                    hiEBTOCNEpwXEG_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1BoHLkEW2qgk3odDwxwUTJVAlCRPn3DTLTS2c87n673+sldOHzKpp+41LLBi5bdi7k8cq0VFXMNAusjf0fyfpaUGsGKcFLnATrPEZblMQoiXbUB9XIo6zYqQ2caGqIGYhKS90PXyED9DdQB1C8RLSAUrZaNeNyDhFBQYbTxACqFs1DEvPQBswDi1rWxIPFrbvwQ3Dvu47KjzCf3mQj0tqoX4Y4DyIOdIWy6D1HSYazHRXQ/gi9L0cDmNO9IfpcqK73itX8KyGF0lqdB8/EIS7xyBuZE0YKsiecvlr2ZAZa1U9wB07ioJ8cuGC6KTVxIs+ED9N4Nx5FxRjMh8XdR35TOeelKrtknU9Vje66uXJBCtMk/UbbLB8efwG2ho/K",id);
                    annotation { "Feature Name" : "Sweep 1" }
                    sweep(context, id + "FKN7UVAxyuWh4OM_1", { "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "profiles" : qUnion([fXyRqhIrxQGprj_query]), "surfaceProfiles" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "path" : qUnion([wGrgFeOfSMskdR_query]), "profileControl" : ProfileControlMode.NONE, "lockFaces" : qUnion([]), "lockDirectionQuery" : qUnion([]), "trimEnds" : true, "defaultScope" : false, "booleanScope" : qUnion([hiEBTOCNEpwXEG_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "extendToFullPath" : true });
                }
            };
        try(features.FKN7UVAxyuWh4OM_1(id));
        features.FhVKA0QeuPYu2Jy_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var giSLUvMWxdxWjP_query;
                    giSLUvMWxdxWjP_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD3S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.4.3$QFovy6bK8UNRleftendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var HAbSOSTIwawShW_query;
                    HAbSOSTIwawShW_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD2S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.3$QFovy6bK8UNRrightendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var UrySPcLOGGmWTL_query;
                    UrySPcLOGGmWTL_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD1S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.5$QFovy6bK8UNRrightstartR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var IKcndySJjNCMeZ_query;
                    IKcndySJjNCMeZ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R5R6R7R8R9RbRcRdReSc$Z2RvcnFGDof0C0M5R5C7S6$VERTEXR7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.4.5$QFovy6bK8UNRleftstartR5R6R7R8S7$isStartTR9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcS8$CAP_EDGER5R6R7R8R9CcA1S-1d.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 6" }
                    fillet(context, id + "FhVKA0QeuPYu2Jy_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([giSLUvMWxdxWjP_query, HAbSOSTIwawShW_query, UrySPcLOGGmWTL_query, IKcndySJjNCMeZ_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.FhVKA0QeuPYu2Jy_1(id));
        features.FI2NHkRGKJfzxsb_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var nuSLgqQvuXPpLf_query;
                    nuSLgqQvuXPpLf_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xI8ymz5NSr9HC0M5R5C7S6$VERTEXR7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.4.5$QFovy6bK8UNRleftstartR5R6R7R8S7$isStartTR9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcS8$CAP_EDGER5R6R7R8R9CcA1S-1c.7.9$booleanopBooleanRcS4$COPY",id);
                    var nXGmJprWtovRKy_query;
                    nXGmJprWtovRKy_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD3S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xI8ymz5NSr9HC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.4.3$QFovy6bK8UNRleftendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var pVNGkqVtTMzVkz_query;
                    pVNGkqVtTMzVkz_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD2S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xI8ymz5NSr9HC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.3$QFovy6bK8UNRrightendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var etsDtlMwRmdenQ_query;
                    etsDtlMwRmdenQ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD1S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xI8ymz5NSr9HC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.5$QFovy6bK8UNRrightstartR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 12" }
                    fillet(context, id + "FI2NHkRGKJfzxsb_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([nuSLgqQvuXPpLf_query, nXGmJprWtovRKy_query, pVNGkqVtTMzVkz_query, etsDtlMwRmdenQ_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FI2NHkRGKJfzxsb_1(id));
        features.FLxZoI3lck8HQW2_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var MxSvbEKYksCXUF_query;
                    MxSvbEKYksCXUF_query=qCompressed(1.0,"&1f4$eJxlUMtygjAU/ZnbZRnjC1gCBkupQBPUsRsmkKiZKkFALH/fqNPOtO7u6zzueXIn8H4Wdb+Y0By4qGUnuF+rozfQEzQELht2zOXuzFqpyhlrmYMWw8dN2leCohHEJJgHkfOWzXCCoxmOvA21QdVyJ0t2aJzRjZiBKFvZ9leUywD/NnQMeDbH2steNq2q70MLPIKdNIgjvVCVqG+SAXeHEHAHUYSMKfhuVC2P5sn6aGJ+srLBRdYirrT66frgjYgDDXHqvWQ4SoN0QwU0n6It9ncDAacFeKjcFsPG3pwPydUrmZApMYlFbJKTgnAi9FE77qvV1t6GkwT/PfKKu59nAf6lO/Gt89V3HZWvbjb4gRs6c191/TQPrWVEdDb79pHBBD+MzOVKE5zX+3G8yJCq6EWIihQ6QLrGSZpdw/oHfUbMMA0bcqUOgpWqcu+FRo3Bi5PNN6PRo0A=",id);
                    var PLvkgfgcHFoINc_query;
                    PLvkgfgcHFoINc_query=qCompressed(1.0,"&1f5$eJxlkNtygjAQhl9me1nHeAIuAYOlVqAJ6tgbJpComSpBiFjevlGnnWm929P/77f75I3h/SzqbjGmOXBRy1bwoFZHv28qaABcNuyYy92ZaanKKdPMRYvBYyftKkHREGISzsLIfcumOMHRFEf+hjqgarmTJTs07vBmzECUWuruqvIY4N+EjgBPZ9iw7GWjVX0v2uAT7KZhHJmGqkR9WxlybwAhdxFFqDeBwIuq5dE62R9NzE921r/IWsSV2X66Hngz4kDnOPVfMhylYbqhAppPoYv9HSDktAAfldti0Dib8yG5spIxmRCL2MQhOSkIJ8IM6VFXrbbOdj5O8N8hv7jzPAsILu2Jb92vrm2pfPWy/o/cwL4Hqu0m+dxeRiRXWqvjo4UFwTyylivjcF7vR/EiQ6qiFyEqUpgP0jVO0uz6rX/SZ8R6Vs+BXKmDYKWqvHtgVCPw42TzDVjzo7g=",id);
                    var bXvWJmgjScQggj_query;
                    bXvWJmgjScQggj_query=qCompressed(1.0,"&1f3$eJxlkN1ygjAQhV9me6ljFAUuAYOlVsAEdewNE0jQTJUgIJa3L+i0M613+/edPbsv9hTWV1G2qylNgItSNoK7pTo7o66CxsBlxc6JPFxZLVU+ZzWz0Gr83InaQlA0gYB4C8+33uM5DrE/x76zpyaoUh5kzk6VNbkLMxB5Leu2p2wG+DehGuD5AndejrKqVfkoGuAQbEVe4HcNVYjyvtLj9hg8biGK0HAGru0Xm7N+MT6qgF+MeHSTpQiKbvulP/AuxIEuceS8xtiPvGhPBVSfok6PDwMepyk4KM/ScWXur6ew90qmZEZ0YhCTJCQlnIhuqNbaYpuZ2XIa4r9DTvrwMxDg3poLz6yvtmmofLPj0Q8+1GDtqqadJUtj45OTyOpnAR3cpa9vth1/3R21YBUjVdCbEAVJu//RHQ6juP/VP3SA2FAfmpAodRIsV4X9CDpKAycI99/wvKLM",id);
                    var uzacZlpMHVoXis_query;
                    uzacZlpMHVoXis_query=qCompressed(1.0,"&1f2$eJxlkNtygjAQhl9me6ljPAGXgMFSK2CCOvaGCSRqpkoiIJa3L+i0M613e/r2/3dfnAmsrqJolhOaAheFrAX3CnV2B20FDYHLkp1TebiySqp8xipmo+XwuRM3WlA0gpD4cz+w35MZjnAww4G7oxaoQh5kzk6lPbovZiDySlZNRzkM8G9Cx4Bnc9x6OcqyUsWjaIJLsB37YdA2lBbFXdLnzhB8biOKUH8KnhPo9dm4mB9lyC9mMrjJQoS6Vb90B94XcaALHLuvCQ5iP95RAeWnqLLjw4DPaQYuyvfZsLR211PUeSUTMiUGMYlFUpIRTkQ7VI0bvdlb+8Ukwn+H3OzhpyfAu9UXvre/mrqm8s1JBj94fwQrT9XNNF2Y64BUSj/zBniLwFhvWvy6PY7DZYKUpjchNMna99EtjuKke9U/tIdY3+hbkCp1EixX2nkELTUGN4x230nEonM=",id);
                    var KDuIeundSCqewz_query;
                    KDuIeundSCqewz_query=qCompressed(1.0,"&1f3$eJxlkNtygjAQhl9me1lGFAQuAYOlKmiCOvaGCSRoRiWcxNKnL+q0M613e/r+/XdfHB1WF151C50kwHglWs68Sp7dQV9Rh8BETc+J2F9oI2Q+oQ211cXwuRN1BSfqCELsT/3AnscTtETBBAXujlggK7EXOT3V9uguTIHnjWi6G+VQQL8J0QBNpqj3chB1I6tH0QQXIzvyw6BvyIJX95U+c4bgM1slqqqMwXOCYn02SvOjDllpxoOrqHhY9NvL24F3IQZkhiL3LUZB5Ec7wqE+8iY9PAz4jKRgr4lXt6uv3D7Ob16xjsfYwCa2cIJTzDDvhxqtKzaZlc30Jfo75KYPP68cvGtbssz+7NqWiHcnHvzgigYrT7bdOJmZ6wCfeNY8CxjgzQJjven5y/aghYtYlQW5cl7gtP8f2aJlFN9+9Q99ValiKBYkUp44zWXhPIKe0sANl7tvH4ajAg==",id);
                    var vToEnhWmnPDOYB_query;
                    vToEnhWmnPDOYB_query=qCompressed(1.0,"&1f2$eJxlkN1ygjAQhV9me1lHFAQvAYOlKGiCOvaGCSRqRiUREEufvqDTzrTe7d+35+y+OAYsr7xo5gZJgfFC1Jx5hTy7/baiDYCJkp5Tsb/SSsh8Qitqa/PBcyduFCfaECLsT/3QniUTtEDhBIXuloxBFmIvcnoq7eF9MQWeV6JqOsqhgH4TogOaTFHr5SDKShaPogUuRnbsR2HbkIoXd0mfOQPwma0RTeuNwHNCtTqbF+ujjNjFSvo3UfBIteqX7sD7IgYkQLH7lqAw9uMt4VAeeZUdHgZ8RjKwV8Qr6+VXbh9nnVds4BE2sYXHOMUZZpi3Q5XeqPVuvAuMBfo75GYPP68cvFt9YTv7s6lrIt6dpP+D94aw9GTdjNLAWoW4kuqZN8ELQnO1bvHr5qBH80STitw4Vzhr30c2aBEn3av+oa8a7Zm9MaRSnjjNpXIeQUvp4EaL7Td4SaKp",id);
                    var ssDmuMlnCGIqYQ_query;
                    ssDmuMlnCGIqYQ_query=qCompressed(1.0,"&1f4$eJxlUNlygjAU/ZnbxzriBj4CBktRwAR17AsTSJSMStjE0q9v1GlnWt/udpZ7XqwxrC686pZjkgDjlWg5cyp5tvtqog2AiZqeE3G40EbIfEYbamrLwfMm6gpOtCEE2J27vrmIZyhE/gz59o5MQVbiIHJ6qs3hnZgCzxvRdDeURQH9NmQEaDZHyksm6kZWj6EBNkZm5Aa+WsiCV3dJl1kDcJmpEU3rTcCx/GJ91kvjow5YacT9q6h4UCj18vbgnYgB8VBkv8XIj9xoRzjUR96k2cOAy0gK5po4dbv6ys3j4uYVj/EE69jAU5zgFDPM1VEz6orNfrr3xiH6e2SnDz+vHJxrW7K9+dm1LRHvVtz/gfdU5o5su0niGWsfq2yy5plBB8fz9fVGEVy22ShYxposyJXzAqcqQLJFYRTfwvoHfdVoT+9NIZHyxGkuC+tRKNQI7CDcfQPSwqN2",id);
                    var khgvZPgQVbKwDy_query;
                    khgvZPgQVbKwDy_query=qCompressed(1.0,"&1f5$eJxlkNtygjAQhl9me1lHPIGXgMFSFDRBHXvDBBI1oxKEiKVP3yjTzrTe7en/99t9cYawvPKymQ9JCoyXoubMK+XZ7eqK0QMmKnpOxf5KlZD5hCpqG/PecyduCk6MPkTYn/qhPUsmaIHCCQrdLRmDLMVe5PRU2f2HMQWeK6Gau8qhgH4TMgA0mSLNchCVkmVbtMDFyI79KNQNWfDysdJnTg98ZhvEMDoj8JywWJ3Ni/VRRexiJd2bKHlU6O2X+4EPIwYkQLH7lqAw9uMt4VAducoOLYDPSAb2inhVvfzK7ePszoqHeIRNbOExTnGGGeZ6SA2aYr0b74LhAv0dcrOW55WDd6svbGd/NnVNxLuTdH/kGnbpyboZpYG1CnEqlZLnZwsTvCA0V2vtcN0cBtE8MWRBbpwXONMfJBu0iJP7t/5JXw3aMTtjSKU8cZrLwmkDrRqAGy2234gao+4=",id);
                    annotation { "Feature Name" : "Fillet 3" }
                    fillet(context, id + "FLxZoI3lck8HQW2_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([MxSvbEKYksCXUF_query, PLvkgfgcHFoINc_query, bXvWJmgjScQggj_query, uzacZlpMHVoXis_query, KDuIeundSCqewz_query, vToEnhWmnPDOYB_query, ssDmuMlnCGIqYQ_query, khgvZPgQVbKwDy_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value });
                }
            };
        try(features.FLxZoI3lck8HQW2_1(id));
        features.F0XwP3nid6ewULJ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vJyLtssVgipEvA_query;
                    vJyLtssVgipEvA_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD2S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$C1nfc2s9YulPC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.3$QFovy6bK8UNRrightendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var stEENkdsQZsbgC_query;
                    stEENkdsQZsbgC_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD1S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$C1nfc2s9YulPC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.5$QFovy6bK8UNRrightstartR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var wbiTkUGErZNwkU_query;
                    wbiTkUGErZNwkU_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$C1nfc2s9YulPC0M5R5C7S6$VERTEXR7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.4.5$QFovy6bK8UNRleftstartR5R6R7R8S7$isStartTR9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcS8$CAP_EDGER5R6R7R8R9CcA1S-1c.7.9$booleanopBooleanRcS4$COPY",id);
                    var KdrpvxAvnamiXy_query;
                    KdrpvxAvnamiXy_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD3S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$C1nfc2s9YulPC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.4.3$QFovy6bK8UNRleftendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 4" }
                    fillet(context, id + "F0XwP3nid6ewULJ_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([vJyLtssVgipEvA_query, stEENkdsQZsbgC_query, wbiTkUGErZNwkU_query, KdrpvxAvnamiXy_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F0XwP3nid6ewULJ_1(id));
        features.Fr8y05LoPF0opkM_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var xckYjBvZqntqnj_query;
                    xckYjBvZqntqnj_query=qCompressed(1.0,"&1f5$eJxlkN1SwjAQhV9mvYShCLS9bEsKEUkxKTp400mbCFFLSlqK9ekNMDqj3u3fOfvt3oRjeDhK0y3HLAchjWqliI0uo4GtOEMQquZlrrZH3ii9n/KGB85y+L+TdpVkzi0kFM8wCe6zKVohMkUk2jAftFFbtefvdXB7MeYg941qurMq5IB+EjYCNJ0hy7JTdaPNtehBRFGQ4oTYhq6kuazEIhwCFoHDHKc/gTgk1bp0D95znYiDlw1OysikstsP5wMvRgLYAqXRPEMkxemGSajfZFPsrgBYsAI+sNeVn2PCjD8/s9IxnVCXetSnOS2ooNIOfb5OkPGPaYC9x99DUXHl6UmIT+1BvAQfXdsydRdmg2+5hX2IddtN8oW3JjTXTaPL/xYuxAvirh+tw/FpN0qWmaMrdpKyooX9IHtCqzQ7f+uPtOfwvtv3Idf6XfK9rsJrYFUjiJLV5gtYIqOx",id);
                    annotation { "Feature Name" : "Chamfer 4" }
                    chamfer(context, id + "Fr8y05LoPF0opkM_1", { "entities" : qUnion([xckYjBvZqntqnj_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.Fr8y05LoPF0opkM_1(id));
        features.FVP1qgvyAy2Wxks_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var oZJrFGaxMUuyHN_query;
                    oZJrFGaxMUuyHN_query=qCompressed(1.0,"&1f5$eJxlkNtygjAQhl9me1lHPIGXgMFSFDRBHXvDBBI1oxKEiKVP3yjTzrTe7en/99t9cYawvPKymQ9JCoyXoubMK+XZ7eqK0QMmKnpOxf5KlZD5hCpqG/PecyduCk6MPkTYn/qhPUsmaIHCCQrdLRmDLMVe5PRU2f2HMQWeK6Gau8qhgH4TMgA0mSLNchCVkmVbtMDFyI79KNQNWfDysdJnTg98ZhvEMDoj8JywWJ3Ni/VRRexiJd2bKHlU6O2X+4EPIwYkQLH7lqAw9uMt4VAducoOLYDPSAb2inhVvfzK7ePszoqHeIRNbOExTnGGGeZ6SA2aYr0b74LhAv0dcrOW55WDd6svbGd/NnVNxLuTdH/kGnbpyboZpYG1CnEqlZLnZwsTvCA0V2vtcN0cBtE8MWRBbpwXONMfJBu0iJP7t/5JXw3aMTtjSKU8cZrLwmkDrRqAGy2234gao+4=",id);
                    var GbDucImRCoZiRt_query;
                    GbDucImRCoZiRt_query=qCompressed(1.0,"&1f3$eJxlkNtygjAQhl9me1lGFAQuAYOlKmiCOvaGCSRoRiWcxNKnL+q0M613e/r+/XdfHB1WF151C50kwHglWs68Sp7dQV9Rh8BETc+J2F9oI2Q+oQ211cXwuRN1BSfqCELsT/3AnscTtETBBAXujlggK7EXOT3V9uguTIHnjWi6G+VQQL8J0QBNpqj3chB1I6tH0QQXIzvyw6BvyIJX95U+c4bgM1slqqqMwXOCYn02SvOjDllpxoOrqHhY9NvL24F3IQZkhiL3LUZB5Ec7wqE+8iY9PAz4jKRgr4lXt6uv3D7Ob16xjsfYwCa2cIJTzDDvhxqtKzaZlc30Jfo75KYPP68cvGtbssz+7NqWiHcnHvzgigYrT7bdOJmZ6wCfeNY8CxjgzQJjven5y/aghYtYlQW5cl7gtP8f2aJlFN9+9Q99ValiKBYkUp44zWXhPIKe0sANl7tvH4ajAg==",id);
                    var tLiDEDXvphSQfv_query;
                    tLiDEDXvphSQfv_query=qCompressed(1.0,"&1f2$eJxlkN1ygjAQhV9me1lHFAQvAYOlKGiCOvaGCSRqRiUREEufvqDTzrTe7d+35+y+OAYsr7xo5gZJgfFC1Jx5hTy7/baiDYCJkp5Tsb/SSsh8Qitqa/PBcyduFCfaECLsT/3QniUTtEDhBIXuloxBFmIvcnoq7eF9MQWeV6JqOsqhgH4TogOaTFHr5SDKShaPogUuRnbsR2HbkIoXd0mfOQPwma0RTeuNwHNCtTqbF+ujjNjFSvo3UfBIteqX7sD7IgYkQLH7lqAw9uMt4VAeeZUdHgZ8RjKwV8Qr6+VXbh9nnVds4BE2sYXHOMUZZpi3Q5XeqPVuvAuMBfo75GYPP68cvFt9YTv7s6lrIt6dpP+D94aw9GTdjNLAWoW4kuqZN8ELQnO1bvHr5qBH80STitw4Vzhr30c2aBEn3av+oa8a7Zm9MaRSnjjNpXIeQUvp4EaL7Td4SaKp",id);
                    var BMQPdLfgwYEWuy_query;
                    BMQPdLfgwYEWuy_query=qCompressed(1.0,"&1f4$eJxlUNlygjAU/ZnbxzriBj4CBktRwAR17AsTSJSMStjE0q9v1GlnWt/udpZ7XqwxrC686pZjkgDjlWg5cyp5tvtqog2AiZqeE3G40EbIfEYbamrLwfMm6gpOtCEE2J27vrmIZyhE/gz59o5MQVbiIHJ6qs3hnZgCzxvRdDeURQH9NmQEaDZHyksm6kZWj6EBNkZm5Aa+WsiCV3dJl1kDcJmpEU3rTcCx/GJ91kvjow5YacT9q6h4UCj18vbgnYgB8VBkv8XIj9xoRzjUR96k2cOAy0gK5po4dbv6ys3j4uYVj/EE69jAU5zgFDPM1VEz6orNfrr3xiH6e2SnDz+vHJxrW7K9+dm1LRHvVtz/gfdU5o5su0niGWsfq2yy5plBB8fz9fVGEVy22ShYxposyJXzAqcqQLJFYRTfwvoHfdVoT+9NIZHyxGkuC+tRKNQI7CDcfQPSwqN2",id);
                    var xjyOgOrpGaDqvW_query;
                    xjyOgOrpGaDqvW_query=qCompressed(1.0,"&1f3$eJxlkN1ygjAQhV9me6ljFAUuAYOlVsAEdewNE0jQTJUgIJa3L+i0M613+/edPbsv9hTWV1G2qylNgItSNoK7pTo7o66CxsBlxc6JPFxZLVU+ZzWz0Gr83InaQlA0gYB4C8+33uM5DrE/x76zpyaoUh5kzk6VNbkLMxB5Leu2p2wG+DehGuD5AndejrKqVfkoGuAQbEVe4HcNVYjyvtLj9hg8biGK0HAGru0Xm7N+MT6qgF+MeHSTpQiKbvulP/AuxIEuceS8xtiPvGhPBVSfok6PDwMepyk4KM/ScWXur6ew90qmZEZ0YhCTJCQlnIhuqNbaYpuZ2XIa4r9DTvrwMxDg3poLz6yvtmmofLPj0Q8+1GDtqqadJUtj45OTyOpnAR3cpa9vth1/3R21YBUjVdCbEAVJu//RHQ6juP/VP3SA2FAfmpAodRIsV4X9CDpKAycI99/wvKLM",id);
                    var EQtVihDYjGvkqp_query;
                    EQtVihDYjGvkqp_query=qCompressed(1.0,"&1f2$eJxlkNtygjAQhl9me6ljPAGXgMFSK2CCOvaGCSRqpkoiIJa3L+i0M613e/r2/3dfnAmsrqJolhOaAheFrAX3CnV2B20FDYHLkp1TebiySqp8xipmo+XwuRM3WlA0gpD4cz+w35MZjnAww4G7oxaoQh5kzk6lPbovZiDySlZNRzkM8G9Cx4Bnc9x6OcqyUsWjaIJLsB37YdA2lBbFXdLnzhB8biOKUH8KnhPo9dm4mB9lyC9mMrjJQoS6Vb90B94XcaALHLuvCQ5iP95RAeWnqLLjw4DPaQYuyvfZsLR211PUeSUTMiUGMYlFUpIRTkQ7VI0bvdlb+8Ukwn+H3OzhpyfAu9UXvre/mrqm8s1JBj94fwQrT9XNNF2Y64BUSj/zBniLwFhvWvy6PY7DZYKUpjchNMna99EtjuKke9U/tIdY3+hbkCp1EixX2nkELTUGN4x230nEonM=",id);
                    var EZeWebtgVKhInB_query;
                    EZeWebtgVKhInB_query=qCompressed(1.0,"&1f4$eJxlUMtygjAU/ZnbZRnjC1gCBkupQBPUsRsmkKiZKkFALH/fqNPOtO7u6zzueXIn8H4Wdb+Y0By4qGUnuF+rozfQEzQELht2zOXuzFqpyhlrmYMWw8dN2leCohHEJJgHkfOWzXCCoxmOvA21QdVyJ0t2aJzRjZiBKFvZ9leUywD/NnQMeDbH2steNq2q70MLPIKdNIgjvVCVqG+SAXeHEHAHUYSMKfhuVC2P5sn6aGJ+srLBRdYirrT66frgjYgDDXHqvWQ4SoN0QwU0n6It9ncDAacFeKjcFsPG3pwPydUrmZApMYlFbJKTgnAi9FE77qvV1t6GkwT/PfKKu59nAf6lO/Gt89V3HZWvbjb4gRs6c191/TQPrWVEdDb79pHBBD+MzOVKE5zX+3G8yJCq6EWIihQ6QLrGSZpdw/oHfUbMMA0bcqUOgpWqcu+FRo3Bi5PNN6PRo0A=",id);
                    var BRfIyFcJumnDlS_query;
                    BRfIyFcJumnDlS_query=qCompressed(1.0,"&1f5$eJxlkNtygjAQhl9me1nHeAIuAYOlVqAJ6tgbJpComSpBiFjevlGnnWm929P/77f75I3h/SzqbjGmOXBRy1bwoFZHv28qaABcNuyYy92ZaanKKdPMRYvBYyftKkHREGISzsLIfcumOMHRFEf+hjqgarmTJTs07vBmzECUWuruqvIY4N+EjgBPZ9iw7GWjVX0v2uAT7KZhHJmGqkR9WxlybwAhdxFFqDeBwIuq5dE62R9NzE921r/IWsSV2X66Hngz4kDnOPVfMhylYbqhAppPoYv9HSDktAAfldti0Dib8yG5spIxmRCL2MQhOSkIJ8IM6VFXrbbOdj5O8N8hv7jzPAsILu2Jb92vrm2pfPWy/o/cwL4Hqu0m+dxeRiRXWqvjo4UFwTyylivjcF7vR/EiQ6qiFyEqUpgP0jVO0uz6rX/SZ8R6Vs+BXKmDYKWqvHtgVCPw42TzDVjzo7g=",id);
                    annotation { "Feature Name" : "Fillet 2" }
                    fillet(context, id + "FVP1qgvyAy2Wxks_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([oZJrFGaxMUuyHN_query, GbDucImRCoZiRt_query, tLiDEDXvphSQfv_query, BMQPdLfgwYEWuy_query, xjyOgOrpGaDqvW_query, EQtVihDYjGvkqp_query, EZeWebtgVKhInB_query, BRfIyFcJumnDlS_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value });
                }
            };
        try(features.FVP1qgvyAy2Wxks_1(id));
        features.FUS4YbvBvhbK8Dl_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var kQbEDwPcfQaHwM_query;
                    kQbEDwPcfQaHwM_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD1S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.5$QFovy6bK8UNRrightstartR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var lKToIbsArqTLFB_query;
                    lKToIbsArqTLFB_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R5R6R7R8R9RbRcRdReSc$Z2RvcnFGDof0C0M5R5C7S6$VERTEXR7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.4.5$QFovy6bK8UNRleftstartR5R6R7R8S7$isStartTR9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcS8$CAP_EDGER5R6R7R8R9CcA1S-1d.7.9$booleanopBooleanRcS4$COPY",id);
                    var bKTjqCHGZIktTN_query;
                    bKTjqCHGZIktTN_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD3S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.4.3$QFovy6bK8UNRleftendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var gVQtiLOgbpcJoS_query;
                    gVQtiLOgbpcJoS_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD2S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.3$QFovy6bK8UNRrightendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var gDEjzVcNGSNbur_query;
                    gDEjzVcNGSNbur_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD2S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$t4ypVf9fK5PEC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.3$QFovy6bK8UNRrightendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var fFQZyuYxIPFXFJ_query;
                    fFQZyuYxIPFXFJ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD1S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$t4ypVf9fK5PEC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.5$QFovy6bK8UNRrightstartR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var yDjtmUfnzgMuUR_query;
                    yDjtmUfnzgMuUR_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$t4ypVf9fK5PEC0M5R5C7S6$VERTEXR7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.4.5$QFovy6bK8UNRleftstartR5R6R7R8S7$isStartTR9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcS8$CAP_EDGER5R6R7R8R9CcA1S-1c.7.9$booleanopBooleanRcS4$COPY",id);
                    var BKPODOjXsvQPoQ_query;
                    BKPODOjXsvQPoQ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD3S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$t4ypVf9fK5PEC0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.4.3$QFovy6bK8UNRleftendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1c.7.9$booleanopBooleanReS4$COPY",id);
                    var QwSKlQzkcFkmRB_query;
                    QwSKlQzkcFkmRB_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD3S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.4.3$QFovy6bK8UNRleftendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var UPCRIHAXLgPBCI_query;
                    UPCRIHAXLgPBCI_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R5R6R7R8R9RbRcRdReSc$Z2RvcnFGDof0C0M5R5C7S6$VERTEXR7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.4.5$QFovy6bK8UNRleftstartR5R6R7R8S7$isStartTR9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcS8$CAP_EDGER5R6R7R8R9CcA1S-1d.7.9$booleanopBooleanRcS4$COPY",id);
                    var VEojxyekVbSyvQ_query;
                    VEojxyekVbSyvQ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD2S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.3$QFovy6bK8UNRrightendR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    var VlqmtSexpcmcCR_query;
                    VlqmtSexpcmcCR_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S6$capPosD1S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA3C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$AUSFsvQznAkLC0M5R7R8R9RaRbRdReRfR10Sc$Z2RvcnFGDof0C0M5R7C8S6$VERTEXR9RaRbCdA1S11.-f$FwvqdfAxyvvSiJB_0ReRfR10Sc.5.5$QFovy6bK8UNRrightstartR7R8R9RaRbCdA1S11.7$FKN7UVAxyuWh4OM_1opSweepReSc$MID_CAP_EDGER7R8R9RaRbCdA1S-1d.7.9$booleanopBooleanReS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 1" }
                    fillet(context, id + "FUS4YbvBvhbK8Dl_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([kQbEDwPcfQaHwM_query, lKToIbsArqTLFB_query, bKTjqCHGZIktTN_query, gVQtiLOgbpcJoS_query, gDEjzVcNGSNbur_query, fFQZyuYxIPFXFJ_query, yDjtmUfnzgMuUR_query, BKPODOjXsvQPoQ_query, QwSKlQzkcFkmRB_query, UPCRIHAXLgPBCI_query, VEojxyekVbSyvQ_query, VlqmtSexpcmcCR_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FUS4YbvBvhbK8Dl_1(id));
        features.FyuM6DHSKaMyEDB_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ngqKxzDdPsmMOP_query;
                    ngqKxzDdPsmMOP_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1BoHLkEW2qgk3odDwxwUTJVAlCRPn3DTLTS2c87n673+sldOHzKpp+41LLBi5bdi7k8cq0VFXMNAusjf0fyfpaUGsGKcFLnATrPEZblMQoiXbUB9XIo6zYqQ2caGqIGYhKS90PXyED9DdQB1C8RLSAUrZaNeNyDhFBQYbTxACqFs1DEvPQBswDi1rWxIPFrbvwQ3Dvu47KjzCf3mQj0tqoX4Y4DyIOdIWy6D1HSYazHRXQ/gi9L0cDmNO9IfpcqK73itX8KyGF0lqdB8/EIS7xyBuZE0YKsiecvlr2ZAZa1U9wB07ioJ8cuGC6KTVxIs+ED9N4Nx5FxRjMh8XdR35TOeelKrtknU9Vje66uXJBCtMk/UbbLB8efwG2ho/K",id);
                    annotation { "Feature Name" : "Transform 1" }
                    transform(context, id + "FyuM6DHSKaMyEDB_1", { "entities" : qUnion([ngqKxzDdPsmMOP_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(-1.65 * millimeter), 'expression' : "-1.65 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2433_REVERT_MORE_CPP_TYPE_TAGS });
                }
            };
        try(features.FyuM6DHSKaMyEDB_1(id));
        features.FXcFNZGRJmSXdTc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RbYAPIXSvhkssr_query;
                    RbYAPIXSvhkssr_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$L6KiyHg8pq9pC0M5R5R6R7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.6$QFovy6bK8UNRbottomR5C7S4$FACER7R8R9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcSa$SWEPT_FACER5R18R7R8R9CcA1S-1a.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "key-bottom" }
                    cPlane(context, id + "FXcFNZGRJmSXdTc_1", { "entities" : qUnion([RbYAPIXSvhkssr_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FXcFNZGRJmSXdTc_1(id));
        features.FCXHSFFoqb9uMdz_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var YoYsnJhCTrNbEJ_query;
                    YoYsnJhCTrNbEJ_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FXcFNZGRJmSXdTc_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "hot-swap-socket-bottom" }
                    cPlane(context, id + "FCXHSFFoqb9uMdz_1", { "entities" : qUnion([YoYsnJhCTrNbEJ_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(0.8 * millimeter), 'expression' : "0.8 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FCXHSFFoqb9uMdz_1(id));
        features.F906yR6C9Ymhh8H_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF906yR6C9Ymhh8H_1 = { "DlmB8crtSCah.bottom" : [9.328737940486017E-5, -0.015, 0.9999999999999999, 0.0, -0.015093287379404859, 0.014906712620595137], "DlmB8crtSCah.top" : [0.0, 0.015, 0.9999999999999999, 0.0, -0.014999999999999998, 0.014999999999999998], "DlmB8crtSCah.left" : [-0.015, 9.18485099360515E-19, 6.123233995736765E-17, 0.9999999999999999, -0.015, 0.014999999999999996], "DlmB8crtSCah.right" : [0.015, 1.770277527067821E-18, 6.123233995736765E-17, 0.9999999999999999, -0.014999999999999996, 0.014999999999999996], "DlmB8crtSCah.middle" : [0.0, 0.0] };
                    {
                    }
                    var OIDwuKPYbLEcqm_query;
                    OIDwuKPYbLEcqm_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FXcFNZGRJmSXdTc_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 3" }
                    var sketch = newSketch(context, id + "F906yR6C9Ymhh8H_1", { "sketchPlane" : qUnion([OIDwuKPYbLEcqm_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "DlmB8crtSCah.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "DlmB8crtSCah.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "DlmB8crtSCah.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "DlmB8crtSCah.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "DlmB8crtSCah.middle", { "construction" : true, "index" : "1" });
                    {
                        skConstraint(sketch, "DlmB8crtSCah.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "DlmB8crtSCah.middle", "localEntity1" : "DlmB8crtSCah.top.start", "localEntity2" : "DlmB8crtSCah.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "DlmB8crtSCah.middle", "localEntity1" : "DlmB8crtSCah.top.end", "localEntity2" : "DlmB8crtSCah.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "DlmB8crtSCah.top", "localSecond" : "DlmB8crtSCah.left" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "DlmB8crtSCah.bottom", "localSecond" : "DlmB8crtSCah.top" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "DlmB8crtSCah.left", "localSecond" : "DlmB8crtSCah.right" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "DlmB8crtSCah.top" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "DlmB8crtSCah.bottom.start", "localSecond" : "DlmB8crtSCah.left.start" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "DlmB8crtSCah.bottom.end", "localSecond" : "DlmB8crtSCah.right.start" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "DlmB8crtSCah.top.start", "localSecond" : "DlmB8crtSCah.left.end" });
                    }
                    {
                        skConstraint(sketch, "DlmB8crtSCah.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "DlmB8crtSCah.top.end", "localSecond" : "DlmB8crtSCah.right.end" });
                    }
                    {
                        var keJKMINFrhtBfA_query;
                        keJKMINFrhtBfA_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "DlmB8crtSCah.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "DlmB8crtSCah.middle", "externalSecond" : qUnion([keJKMINFrhtBfA_query]) });
                    }
                    {
                        skConstraint(sketch, "bxt78g1WXd5F", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "DlmB8crtSCah.left", "localSecond" : "DlmB8crtSCah.bottom" });
                    }
                    {
                        skConstraint(sketch, "E1bIBoKv58zU", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "DlmB8crtSCah.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(30 * millimeter), 'expression' : "30 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.2701884956006851, "labelDistance" : -0.006097026169300079 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessF906yR6C9Ymhh8H_1);
                    skSolve(sketch);
                }
            };
        try(features.F906yR6C9Ymhh8H_1(id));
        features.F2VN5wi0Nw5VWHN_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dBWpcylMmEtCgJ_query;
                    dBWpcylMmEtCgJ_query = qSketchRegion(id + "F906yR6C9Ymhh8H_1", true);
                    var YhETerTMKmvVNP_query;
                    YhETerTMKmvVNP_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1BoHLkEW2qgk3odDwxwUTJVAlCRPn3DTLTS2c87n673+sldOHzKpp+41LLBi5bdi7k8cq0VFXMNAusjf0fyfpaUGsGKcFLnATrPEZblMQoiXbUB9XIo6zYqQ2caGqIGYhKS90PXyED9DdQB1C8RLSAUrZaNeNyDhFBQYbTxACqFs1DEvPQBswDi1rWxIPFrbvwQ3Dvu47KjzCf3mQj0tqoX4Y4DyIOdIWy6D1HSYazHRXQ/gi9L0cDmNO9IfpcqK73itX8KyGF0lqdB8/EIS7xyBuZE0YKsiecvlr2ZAZa1U9wB07ioJ8cuGC6KTVxIs+ED9N4Nx5FxRjMh8XdR35TOeelKrtknU9Vje66uXJBCtMk/UbbLB8efwG2ho/K",id);
                    annotation { "Feature Name" : "Extrude 2" }
                    extrude(context, id + "F2VN5wi0Nw5VWHN_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([dBWpcylMmEtCgJ_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(6.5 * millimeter), 'expression' : "6.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([YhETerTMKmvVNP_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.F2VN5wi0Nw5VWHN_1(id));
        features.Fcjmk8kpkXtQDvl_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFcjmk8kpkXtQDvl_1 = { "p4LrqJwpwdSU" : [0.0, 0.0, 1.0, 0.0, 0.0019939000000000003, -1.0], "3toV5mC8pmYh" : [0.002540000000000001, -0.005080000000000001, 1.0, 6.123233995736766E-17, 0.0015, -1.0], "9yBnESDv2zbN" : [-0.0038099999999999996, -0.00254, 1.0, 6.123233995736766E-17, 0.0015, -1.0], "FoAq1Ia0HlEE" : [-0.005080000000000001, 0.0, 1.0, 6.123233995736766E-17, 9.525E-4, -1.0], "3rC2E0Glwi4E" : [0.005080000000000003, 1.734723475976807E-18, 1.0, 0.0, 9.525E-4, -1.0], "jg1H148Ce1EL" : [6.916689215265895E-4, 0.0, 1.0, 0.0, -0.005771668921526591, 0.004388331078473413], "VOWULF4IERho" : [0.0, 0.0] };
                    {
                    }
                    var ipuSkqHCxAfiIr_query;
                    ipuSkqHCxAfiIr_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FXcFNZGRJmSXdTc_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 4" }
                    var sketch = newSketch(context, id + "Fcjmk8kpkXtQDvl_1", { "sketchPlane" : qUnion([ipuSkqHCxAfiIr_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "p4LrqJwpwdSU", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "3toV5mC8pmYh", { "construction" : false, "index" : "2" });
                    skCircle(sketch, "9yBnESDv2zbN", { "construction" : false, "index" : "3" });
                    skCircle(sketch, "FoAq1Ia0HlEE", { "construction" : false, "index" : "4" });
                    skCircle(sketch, "3rC2E0Glwi4E", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "jg1H148Ce1EL", { "construction" : true, "index" : "1" });
                    skPoint(sketch, "VOWULF4IERho", { "construction" : false, "index" : "1" });
                    {
                        var rMvYbxXYiXVuaM_query;
                        rMvYbxXYiXVuaM_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "p4LrqJwpwdSU.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "p4LrqJwpwdSU.center", "externalSecond" : qUnion([rMvYbxXYiXVuaM_query]) });
                    }
                    {
                        skConstraint(sketch, "l9rnlaXNABAm", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "p4LrqJwpwdSU", "length" : { 'value' : try(0.157 * inch), 'expression' : "0.157 in" }.value, "labelRatio" : 4.064331666255077, "labelAngle" : -2.1701973873706533 * radian });
                    }
                    {
                        skConstraint(sketch, "Bll0u1C1AU9p", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "localFirst" : "3toV5mC8pmYh.center", "localSecond" : "p4LrqJwpwdSU.center", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(0.2 * inch), 'expression' : "0.2 in" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6265060186968403, "labelDistance" : 0.0033049180638045073 * meter });
                    }
                    {
                        skConstraint(sketch, "hI32vTTa3qXR", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "localFirst" : "p4LrqJwpwdSU.center", "localSecond" : "3toV5mC8pmYh.center", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(0.1 * inch), 'expression' : "0.1 in" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.7120000467470733, "labelDistance" : 0.00945573765784502 * meter });
                    }
                    {
                        skConstraint(sketch, "ZNlr8TFlRLCf", { "constraintType" : ConstraintType.DISTANCE, "index" : "3", "name" : "", "localFirst" : "9yBnESDv2zbN.center", "localSecond" : "p4LrqJwpwdSU.center", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(0.1 * inch), 'expression' : "0.1 in" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6274509799046154, "labelDistance" : -0.0013311472721397877 * meter });
                    }
                    {
                        skConstraint(sketch, "ZlyHo6WzvBsJ", { "constraintType" : ConstraintType.DISTANCE, "index" : "4", "name" : "", "localFirst" : "9yBnESDv2zbN.center", "localSecond" : "p4LrqJwpwdSU.center", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(0.15 * inch), 'expression' : "0.15 in" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4764150988540245, "labelDistance" : -0.009772131287306546 * meter });
                    }
                    {
                        skConstraint(sketch, "VB2e07ZghMwu", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "9yBnESDv2zbN", "localSecond" : "3toV5mC8pmYh" });
                    }
                    {
                        skConstraint(sketch, "nSuWkVbOJ9cM", { "constraintType" : ConstraintType.DIAMETER, "index" : "2", "name" : "", "localFirst" : "3toV5mC8pmYh", "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "labelRatio" : 5.2514190792400415, "labelAngle" : -0.3338939198771448 * radian });
                    }
                    {
                        skConstraint(sketch, "Tev3CBOg7UMN", { "constraintType" : ConstraintType.DIAMETER, "index" : "3", "name" : "", "localFirst" : "FoAq1Ia0HlEE", "length" : { 'value' : try(0.075 * inch), 'expression' : "0.075 in" }.value, "labelRatio" : 5.774436687463693, "labelAngle" : 2.825661308431657 * radian });
                    }
                    {
                        skConstraint(sketch, "o9XrG8ga0VVi", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "3rC2E0Glwi4E", "localSecond" : "FoAq1Ia0HlEE" });
                    }
                    {
                        skConstraint(sketch, "UiPoSYaJlmT8", { "constraintType" : ConstraintType.DISTANCE, "index" : "5", "name" : "", "localFirst" : "FoAq1Ia0HlEE.center", "localSecond" : "p4LrqJwpwdSU.center", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(0.2 * inch), 'expression' : "0.2 in" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5460876879647175, "labelDistance" : -0.005634615896269679 * meter });
                    }
                    {
                        skConstraint(sketch, "jg1H148Ce1EL.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "jg1H148Ce1EL.start", "localSecond" : "FoAq1Ia0HlEE.center" });
                    }
                    {
                        skConstraint(sketch, "jg1H148Ce1EL.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "jg1H148Ce1EL.end", "localSecond" : "3rC2E0Glwi4E.center" });
                    }
                    {
                        skConstraint(sketch, "1Zj5OkbYy9s4", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "jg1H148Ce1EL" });
                    }
                    {
                        skConstraint(sketch, "VOWULF4IERho.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "VOWULF4IERho", "localEntity2" : "jg1H148Ce1EL" });
                    }
                    {
                        skConstraint(sketch, "IAbldR4qd6iQ", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "VOWULF4IERho", "localSecond" : "p4LrqJwpwdSU.center" });
                    }
                    skSetInitialGuess(sketch, initialGuessFcjmk8kpkXtQDvl_1);
                    skSolve(sketch);
                }
            };
        try(features.Fcjmk8kpkXtQDvl_1(id));
        features.F49oEu3hjAASLJK_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var uYNTZBGMKBjFLg_query;
                    uYNTZBGMKBjFLg_query = qSketchRegion(id + "Fcjmk8kpkXtQDvl_1", true);
                    var iauTpRGFMdfaGE_query;
                    iauTpRGFMdfaGE_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1BQDgGCJaqaBN68MQEEyVTJRgiyt8XdKaXznh8b/ft29230IWvq9D92qOWDVy27FzK45UZqeqYGYastf0fyftGUGsGG5Iu0gytihhvcRbjLNrRAJSWR1mzU4ucaLp2KQNRG2n68SpkgP8G6gCOF5iWUMnWKP1c+hARjPJ0kw2AaoR+vEx5aEPKkUUta+JBcusu/IDufddR+RkW05vUYtMM3y9jnIcQB7rEefRR4CxP8x0V0P4Is6+eBlJO94PQV6K63iuX/ndGSmWMOo+eiUNc4pE58QkjJdkTTt8tezIDo5oXuAMncTAvCC4M3VSGOJE3hE9QhEcSnYNsqWHa5MSPymfGAJJ7gANdO+eFqrpsVUxVg+9GX7kg5dgS2hajwi/ex5KR",id);
                    var GhguzjXyChAdOm_query;
                    GhguzjXyChAdOm_query=qCompressed(1.0,"&1bb$eJx9UEtzgjAQ/jPbYx1BoHLkEW2qgk3odDwxwUTJVAlCRPn3DTLTS2c87n673+sldOHzKpp+41LLBi5bdi7k8cq0VFXMNAusjf0fyfpaUGsGKcFLnATrPEZblMQoiXbUB9XIo6zYqQ2caGqIGYhKS90PXyED9DdQB1C8RLSAUrZaNeNyDhFBQYbTxACqFs1DEvPQBswDi1rWxIPFrbvwQ3Dvu47KjzCf3mQj0tqoX4Y4DyIOdIWy6D1HSYazHRXQ/gi9L0cDmNO9IfpcqK73itX8KyGF0lqdB8/EIS7xyBuZE0YKsiecvlr2ZAZa1U9wB07ioJ8cuGC6KTVxIs+ED9N4Nx5FxRjMh8XdR35TOeelKrtknU9Vje66uXJBCtMk/UbbLB8efwG2ho/K",id);
                    annotation { "Feature Name" : "Extrude 3" }
                    extrude(context, id + "F49oEu3hjAASLJK_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([uYNTZBGMKBjFLg_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : false, "depth" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "endBoundEntityFace" : qUnion([iauTpRGFMdfaGE_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([GhguzjXyChAdOm_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.F49oEu3hjAASLJK_1(id));
        features.FZQ0o6vx5P2us8K_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFZQ0o6vx5P2us8K_1 = { "krPf7YHvWF0H" : [-0.008438774574552999, -0.005489999999999999, -1.0, -1.2246467991473532E-16, 0.001061225425447003, -0.002128774574552999], "gXTGDbRH7sha" : [-0.006308963619103732, -0.005608757487923135, -0.008726535498374082, 0.9999619230641714, 1.1876201001656994E-4, -0.0016713061502939021], "J0WIag7XvmHx" : [-0.011357861113601502, -0.007280000000000003, -1.0, -1.2246467991473532E-16, -0.00506348220694696, -0.0203578611136015], "sgzTTOalqJpX" : [0.009, -0.005112359452149495, 0.0, 1.0, -0.0021676405478505047, 0.0025323594521494954], "egLjlvTTe9Gm" : [-0.027624168641672324, -0.0025800000000000003, 1.0, 0.0, 0.036624168641672325, 0.02814740757241596], "SFTBtL5wZ3um" : [-0.004755200993197502, 0.0018491369933704399, 0.7660444431189781, -0.6427876096865393, 0.006890513953015282, 0.004105768302935143], "Bf8qWoRjU2PN" : [-0.011528662364760281, -7.899999999999999E-4, 1.0, 0.0, 0.009918662364760283, 0.00202866236476028], "xVGYVIolSSXg" : [-0.0095, -0.006163005295463021, 1.2246467991473532E-16, -1.0, -0.005373005295463021, -6.730052954630212E-4], "2pEkLO5swYnd" : [-0.011729449114762246, -0.00314, 1.0, 0.0, -0.0032705508852377534, 0.0022294491147622462], "c8SWOZKXyCat" : [-0.007676365815103054, -0.004930000000000002, -1.0, -1.2246467991473532E-16, -0.011176365815103053, -0.016676365815103053], "sOtbcbtB3LDx" : [0.009, -3.4191147069247976E-4, 0.0, 1.0, -0.00223808852930752, 0.01076191147069248], "SjcMmALKAv3c" : [0.009371767025110014, 0.01042, -1.0, -1.2246467991473532E-16, 3.7176702511001504E-4, 0.003871767025110014], "InmkH4QhxxZl" : [0.005500000000000001, -4.191147069247843E-5, 6.123233995736766E-17, -1.0, -0.010461911470692479, 0.002538088529307522] };
                    {
                    }
                    var ykVnpHUdxJNjoy_query;
                    ykVnpHUdxJNjoy_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FCXHSFFoqb9uMdz_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 5" }
                    var sketch = newSketch(context, id + "FZQ0o6vx5P2us8K_1", { "sketchPlane" : qUnion([ykVnpHUdxJNjoy_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "krPf7YHvWF0H", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "gXTGDbRH7sha", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "J0WIag7XvmHx", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "sgzTTOalqJpX", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "egLjlvTTe9Gm", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "SFTBtL5wZ3um", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "Bf8qWoRjU2PN", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "xVGYVIolSSXg", { "construction" : false, "index" : "8" });
                    skLineSegment(sketch, "2pEkLO5swYnd", { "construction" : true, "index" : "9" });
                    skLineSegment(sketch, "c8SWOZKXyCat", { "construction" : true, "index" : "10" });
                    skLineSegment(sketch, "sOtbcbtB3LDx", { "construction" : true, "index" : "11" });
                    skLineSegment(sketch, "SjcMmALKAv3c", { "construction" : true, "index" : "12" });
                    skLineSegment(sketch, "InmkH4QhxxZl", { "construction" : true, "index" : "13" });
                    {
                        skConstraint(sketch, "krPf7YHvWF0H.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "krPf7YHvWF0H" });
                    }
                    {
                        skConstraint(sketch, "gXTGDbRH7sha.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "gXTGDbRH7sha.start", "localSecond" : "krPf7YHvWF0H.end" });
                    }
                    {
                        skConstraint(sketch, "J0WIag7XvmHx.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "J0WIag7XvmHx.start", "localSecond" : "gXTGDbRH7sha.end" });
                    }
                    {
                        skConstraint(sketch, "J0WIag7XvmHx.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "J0WIag7XvmHx" });
                    }
                    {
                        skConstraint(sketch, "sgzTTOalqJpX.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "sgzTTOalqJpX.start", "localSecond" : "J0WIag7XvmHx.end" });
                    }
                    {
                        skConstraint(sketch, "sgzTTOalqJpX.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "sgzTTOalqJpX" });
                    }
                    {
                        skConstraint(sketch, "egLjlvTTe9Gm.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "egLjlvTTe9Gm.start", "localSecond" : "sgzTTOalqJpX.end" });
                    }
                    {
                        skConstraint(sketch, "egLjlvTTe9Gm.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "3", "name" : "", "localFirst" : "egLjlvTTe9Gm" });
                    }
                    {
                        skConstraint(sketch, "SFTBtL5wZ3um.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "SFTBtL5wZ3um.start", "localSecond" : "egLjlvTTe9Gm.end" });
                    }
                    {
                        skConstraint(sketch, "Bf8qWoRjU2PN.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "Bf8qWoRjU2PN.start", "localSecond" : "SFTBtL5wZ3um.end" });
                    }
                    {
                        skConstraint(sketch, "Bf8qWoRjU2PN.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "4", "name" : "", "localFirst" : "Bf8qWoRjU2PN" });
                    }
                    {
                        skConstraint(sketch, "xVGYVIolSSXg.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "xVGYVIolSSXg.start", "localSecond" : "Bf8qWoRjU2PN.end" });
                    }
                    {
                        skConstraint(sketch, "xVGYVIolSSXg.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "xVGYVIolSSXg.end", "localSecond" : "krPf7YHvWF0H.start" });
                    }
                    {
                        skConstraint(sketch, "wfqNl8Mc7Wjd", { "constraintType" : ConstraintType.VERTICAL, "index" : "2", "name" : "", "localFirst" : "xVGYVIolSSXg" });
                    }
                    {
                        skConstraint(sketch, "FwTOOdN9p0ex", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "xVGYVIolSSXg", "localSecond" : "sgzTTOalqJpX" });
                    }
                    {
                        skConstraint(sketch, "3zXMU9rbIrt8", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "xVGYVIolSSXg", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.7 * millimeter), 'expression' : "4.7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.34832776829388923, "labelDistance" : 0.00696657115501002 * meter });
                    }
                    {
                        skConstraint(sketch, "2pEkLO5swYnd.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "5", "name" : "", "localFirst" : "2pEkLO5swYnd" });
                    }
                    {
                        skConstraint(sketch, "2pEkLO5swYnd.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "2pEkLO5swYnd.end", "localSecond" : "xVGYVIolSSXg" });
                    }
                    {
                        skConstraint(sketch, "c8SWOZKXyCat.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "6", "name" : "", "localFirst" : "c8SWOZKXyCat" });
                    }
                    {
                        skConstraint(sketch, "c8SWOZKXyCat.endSnap1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "c8SWOZKXyCat.end", "localSecond" : "sgzTTOalqJpX" });
                    }
                    {
                        skConstraint(sketch, "CdaCkYpR4MAR", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "c8SWOZKXyCat", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-5.5 * millimeter), 'expression' : "-5.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.460384797166407, "labelDistance" : -0.006776380818337202 * meter });
                    }
                    {
                        skConstraint(sketch, "AxnpVy6rI2Yb", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "c8SWOZKXyCat", "localSecond" : "2pEkLO5swYnd" });
                    }
                    {
                        skConstraint(sketch, "E6KjVkS8oHg2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "xVGYVIolSSXg", "localEntity2" : "2pEkLO5swYnd.end" });
                    }
                    {
                        skConstraint(sketch, "wxz5WDVxFL6k", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localEntity1" : "c8SWOZKXyCat.end", "localEntity2" : "sgzTTOalqJpX" });
                    }
                    {
                        skConstraint(sketch, "sOtbcbtB3LDx.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "sOtbcbtB3LDx.start", "localSecond" : "sgzTTOalqJpX.end" });
                    }
                    {
                        skConstraint(sketch, "sOtbcbtB3LDx.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "4", "name" : "", "localFirst" : "sOtbcbtB3LDx" });
                    }
                    {
                        skConstraint(sketch, "SjcMmALKAv3c.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "SjcMmALKAv3c.start", "localSecond" : "sOtbcbtB3LDx.end" });
                    }
                    {
                        skConstraint(sketch, "SjcMmALKAv3c.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "7", "name" : "", "localFirst" : "SjcMmALKAv3c" });
                    }
                    {
                        skConstraint(sketch, "InmkH4QhxxZl.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "InmkH4QhxxZl.start", "localSecond" : "SjcMmALKAv3c.end" });
                    }
                    {
                        skConstraint(sketch, "InmkH4QhxxZl.endSnap0", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "InmkH4QhxxZl", "localSecond" : "egLjlvTTe9Gm" });
                    }
                    {
                        skConstraint(sketch, "InmkH4QhxxZl.endSnap1", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "8", "name" : "", "localFirst" : "InmkH4QhxxZl.end", "localSecond" : "sgzTTOalqJpX.end" });
                    }
                    {
                        skConstraint(sketch, "yaetUsolBk01", { "constraintType" : ConstraintType.LENGTH, "index" : "3", "name" : "", "localFirst" : "SjcMmALKAv3c", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -0.7363023815752862, "labelDistance" : -5.866493412625441E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "js5SYcu5EE5U", { "constraintType" : ConstraintType.LENGTH, "index" : "4", "name" : "", "localFirst" : "sOtbcbtB3LDx", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(13 * millimeter), 'expression' : "13 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.36821827911398197, "labelDistance" : 0.007348041767748673 * meter });
                    }
                    {
                        var DJwlKttpYZbXVZ_query;
                        DJwlKttpYZbXVZ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9yBnESDv2zbNcenter",id);
                        skConstraint(sketch, "SaUlgQr71BLw", { "constraintType" : ConstraintType.DISTANCE, "index" : "8", "name" : "", "externalFirst" : qUnion([DJwlKttpYZbXVZ_query]), "localSecond" : "SFTBtL5wZ3um.end", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(2.2 * millimeter), 'expression' : "2.2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5358491139336511, "labelDistance" : 0.0047585705919563764 * meter });
                    }
                    {
                        skConstraint(sketch, "gHddHcz4oSOM", { "constraintType" : ConstraintType.ANGLE, "index" : "1", "name" : "", "localFirst" : "SFTBtL5wZ3um", "localSecond" : "Bf8qWoRjU2PN", "angle" : { 'value' : try(40 * degree), 'expression' : "40 deg" }.value, "clockwise" : false, "aligned" : true, "flipped" : false, "labelAngle" : 0.5050221913836793 * radian, "labelDistance" : 0.005167837857858196 * meter });
                    }
                    {
                        var ngBiaHLKzjJpJm_query;
                        ngBiaHLKzjJpJm_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9yBnESDv2zbNcenter",id);
                        skConstraint(sketch, "bT8iyFfC4mlo", { "constraintType" : ConstraintType.DISTANCE, "index" : "9", "name" : "", "externalFirst" : qUnion([ngBiaHLKzjJpJm_query]), "localSecond" : "krPf7YHvWF0H.end", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(-2.5 * millimeter), 'expression' : "-2.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5164577711176036, "labelDistance" : 0.006168114309168932 * meter });
                    }
                    {
                        skConstraint(sketch, "dkUnc0yluCv8", { "constraintType" : ConstraintType.DISTANCE, "index" : "10", "name" : "", "localFirst" : "xVGYVIolSSXg", "localSecond" : "sgzTTOalqJpX", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(18.5 * millimeter), 'expression' : "18.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.5675633475466658, "labelDistance" : -0.009773502076268198 * meter });
                    }
                    {
                        var wibIWfhiYeJXsW_query;
                        wibIWfhiYeJXsW_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$VOWULF4IERho",id);
                        skConstraint(sketch, "usLSSovYqeFf", { "constraintType" : ConstraintType.DISTANCE, "index" : "11", "name" : "", "externalFirst" : qUnion([wibIWfhiYeJXsW_query]), "localSecond" : "xVGYVIolSSXg", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(9.5 * millimeter), 'expression' : "9.5 mm" }.value, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 0.4010249810183751, "labelDistance" : 0.007209706170260906 * meter });
                    }
                    {
                        var WoyNgdQvFdRfqQ_query;
                        WoyNgdQvFdRfqQ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$3toV5mC8pmYhcenter",id);
                        skConstraint(sketch, "hp1Eu7V80o1O", { "constraintType" : ConstraintType.DISTANCE, "index" : "12", "name" : "", "externalFirst" : qUnion([WoyNgdQvFdRfqQ_query]), "localSecond" : "c8SWOZKXyCat", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.15 * millimeter), 'expression' : "0.15 mm" }.value, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 7.222208786436505, "labelDistance" : 0.010183278098702432 * meter });
                    }
                    {
                        var qjcMgehLDfPrdW_query;
                        qjcMgehLDfPrdW_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9yBnESDv2zbNcenter",id);
                        skConstraint(sketch, "YXR7KyR26u2Q", { "constraintType" : ConstraintType.DISTANCE, "index" : "13", "name" : "", "externalFirst" : qUnion([qjcMgehLDfPrdW_query]), "localSecond" : "2pEkLO5swYnd", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.6 * millimeter), 'expression' : "0.6 mm" }.value, "halfSpace1" : DimensionHalfSpace.LEFT, "labelRatio" : 4.726157407416034, "labelDistance" : 0.0026547076702117915 * meter });
                    }
                    {
                        skConstraint(sketch, "xNcOlc9HBz8B", { "constraintType" : ConstraintType.ANGLE, "index" : "2", "name" : "", "localFirst" : "xVGYVIolSSXg", "localSecond" : "gXTGDbRH7sha", "angle" : { 'value' : try(0.5 * degree), 'expression' : "0.5 deg" }.value, "clockwise" : false, "aligned" : false, "flipped" : false, "labelAngle" : 0.5855954295308037 * radian, "labelDistance" : 0.0031573422140536668 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFZQ0o6vx5P2us8K_1);
                    skSolve(sketch);
                }
            };
        try(features.FZQ0o6vx5P2us8K_1(id));
        features.FPbpPOnoysF3nj4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var HcUwukKmQqYXCn_query;
                    HcUwukKmQqYXCn_query = qSketchRegion(id + "FZQ0o6vx5P2us8K_1", true);
                    var tqjMzAoJWNFYdg_query;
                    tqjMzAoJWNFYdg_query=qCompressed(1.0,"&1c4$eJx9UMFygjAU/JnXYx1BQDgGCJaqaBN68MQEEyVTJRgiyt8XdKaXznh8b/ft29230IWvq9D92qOWDVy27FzK45UZqeqYGYastf0fyftGUGsGG5Iu0gytihhvcRbjLNrRAJSWR1mzU4ucaLp2KQNRG2n68SpkgP8G6gCOF5iWUMnWKP1c+hARjPJ0kw2AaoR+vEx5aEPKkUUta+JBcusu/IDufddR+RkW05vUYtMM3y9jnIcQB7rEefRR4CxP8x0V0P4Is6+eBlJO94PQV6K63iuX/ndGSmWMOo+eiUNc4pE58QkjJdkTTt8tezIDo5oXuAMncTAvCC4M3VSGOJE3hE9QhEcSnYNsqWHa5MSPymfGAJJ7gANdO+eFqrpsVUxVg+9GX7kg5dgS2hajwi/ex5KR",id);
                    var HvWtCGKRvfCtoo_query;
                    HvWtCGKRvfCtoo_query=qCompressed(1.0,"&506$eJyNk9t2ojAUhl8mc6mLhINwCQjKiGATapdzw0JIC1MxGOKBPv1E7MG2085cwMLs0/f/O/5wdHCzp7ybG2QNCsqrAy18zmpXmesEIlBUbVavq4d9Jiq2HWcis+EcfY4kXUMJVEGMg0kQ2WE69hZeNPYid0UswHj1UG2zTWtrfeMM0K2oRHeucjLgvf4gGvDGE0+ylFUrGL8cmsDFnp0EcSQDrKG8HxkUDgJBYUMC4dAA/vGwK+7tU3c4kOqnkyrHitO4kdN3Z4F9owKQmZe409SLkiBZEQraRyry8gIQFCSXjW58duiM9cy8jfCaCXExA+vYwCNsYguvcY4LTMkAqkMVCNZ8E9fAht6LbxJ0IL0pBdbdkRTvxOPVJcnNL8Is4J8sz+JbrZ6w8hCFqcIa7yT4vqA4l06SO2+RpH0hPO8GI+lXEi/iMJ6s5GfvdEVb25AUBoYYWs/DfNv1zsPICFQtERkXvoSDuWwrHbcX6TmhR1f693N7rGLNRu8lvdAOKPCdqLmtRzvzVxsXOzNVnsXmIDRmVTd9MJud1WCoyGoE35ePgD+LRrdLucX9XanF8xSyhhwpba6k9tgfagfIGo6kV2vGNjTbssa5fMgyDbjxYvV/MjAyXmlPgdnVT3pEuDV9T4tRIbMQvT5SoTxS0acBKlb1r2c8/TY8bu0TOzCXGGp/cUSun5udoods4cvFP/aOuGVW31Pee+KE8m/2tqmPs7GaY2hck2pnUg1dLsNVtvb1Ri3F6LDhWqu6LM1pCl/4hwOogfGmdsycC+Jm5QelmvVy0VVL5hrg+7j5j3gG3nQglFwxQgmJlpF+rJToqC/vplEPiVRZALPre6LS4QAV8qFA2qcDsgiD5A+HGn4I",id);
                    annotation { "Feature Name" : "Extrude 4" }
                    extrude(context, id + "FPbpPOnoysF3nj4_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([HcUwukKmQqYXCn_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([tqjMzAoJWNFYdg_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([HvWtCGKRvfCtoo_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FPbpPOnoysF3nj4_1(id));
        features.FNrDn0raUUo4Nmq_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFNrDn0raUUo4Nmq_1 = { "bdgdr4aIM6GD.0" : [-0.008, -0.0057500000000000025, 0.0, -1.0, -8.100000000000017E-4, -0.004710000000000002], "bdgdr4aIM6GD.1" : [0.0048000000000000004, -0.0010399999999999997, -1.0, 0.0, 0.0128, 0.006591985117133099], "bdgdr4aIM6GD.2" : [-9.185659873960344E-5, -0.0024665772127379568, -0.7660444431189782, 0.6427876096865393, 0.0022193601607125558, -5.653854893675848E-4], "bdgdr4aIM6GD.3" : [-0.004725000000000001, -0.002830000000000001, -1.0, 0.0, -0.00506625381361054, -0.014224999999999998], "bdgdr4aIM6GD.4" : [0.009500000000000001, -0.0047, 0.0, 1.0, 0.0018699999999999993, -0.0020300000000000006], "bdgdr4aIM6GD.5" : [-0.005250000000000003, -0.0067300000000000025, 1.0, 1.424618144439577E-16, 0.014750000000000001, 0.0032552240478767435], "bdgdr4aIM6GD.6" : [-0.0010185121211425804, -0.007549182620507608, 0.7660444431189782, -0.6427876096865391, -0.001274421921273634, -0.0040591675713537775], "bdgdr4aIM6GD.7" : [0.004274999999999999, -0.004939999999999998, 1.0, 2.0700757469890294E-16, -0.0084030148828669, -0.012275], "Zti4BEyqms02" : [-0.008, -0.002358763690043137, -1.2246467991473532E-16, 1.0, -0.0025812363099568638, -0.005581236309956862], "lg095UfYexlp" : [-0.0015650663828973561, -0.00794, 1.0, 0.0, -0.006434933617102642, 5.65066382897358E-4], "2YRUDRRgmKAs" : [-9.999999999999987E-4, -0.002712973649270388, 1.224646799147353E-16, -1.0, 0.005227026350729611, 0.00485174248526027], "5rM1Ie2JSsoI" : [0.009500000000000001, 1.990836551053316E-4, 0.0, 1.0, -0.0030290836551053325, 0.009970916344894668], "SXlQ4h5kGTrr" : [0.007710107368094141, 0.01017, -1.0, -1.224646799147353E-16, -0.001789892631905857, 7.101073680941426E-4], "eGwrXlztQ96Y" : [0.007000000000000003, 1.990836551053316E-4, 1.2246467991473532E-16, -1.0, -0.009970916344894668, 0.0030290836551053325], "bdgdr4aIM6GD.6.offset" : [0.0, 0.0, 0.0, 0.0], "bdgdr4aIM6GD.0.offset" : [0.0, 0.0, 0.0, 0.0], "bdgdr4aIM6GD.5.offset" : [0.0, 0.0, 0.0, 0.0], "bdgdr4aIM6GD.1.offset" : [0.0, 0.0, 0.0, 0.0], "bdgdr4aIM6GD.2.offset" : [0.0, 0.0, 0.0, 0.0], "bdgdr4aIM6GD.4.offset" : [0.0, 0.0, 0.0, 0.0], "bdgdr4aIM6GD.3.offset" : [0.0, 0.0, 0.0, 0.0] };
                    {
                    }
                    var DPcdRqQwcXzDGW_query;
                    DPcdRqQwcXzDGW_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FCXHSFFoqb9uMdz_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 6" }
                    var sketch = newSketch(context, id + "FNrDn0raUUo4Nmq_1", { "sketchPlane" : qUnion([DPcdRqQwcXzDGW_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "bdgdr4aIM6GD.0", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.1", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.2", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.3", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.4", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.5", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.6", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "bdgdr4aIM6GD.7", { "construction" : false, "index" : "8" });
                    skLineSegment(sketch, "Zti4BEyqms02", { "construction" : true, "index" : "9" });
                    skLineSegment(sketch, "lg095UfYexlp", { "construction" : true, "index" : "10" });
                    skLineSegment(sketch, "2YRUDRRgmKAs", { "construction" : true, "index" : "11" });
                    skLineSegment(sketch, "5rM1Ie2JSsoI", { "construction" : true, "index" : "12" });
                    skLineSegment(sketch, "SXlQ4h5kGTrr", { "construction" : true, "index" : "13" });
                    skLineSegment(sketch, "eGwrXlztQ96Y", { "construction" : true, "index" : "14" });
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "bdgdr4aIM6GD.7.start", "localSecond" : "bdgdr4aIM6GD.6.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "bdgdr4aIM6GD.6.start", "localSecond" : "bdgdr4aIM6GD.5.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "bdgdr4aIM6GD.4.start", "localSecond" : "bdgdr4aIM6GD.3.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "bdgdr4aIM6GD.1.start", "localSecond" : "bdgdr4aIM6GD.0.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi4", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "bdgdr4aIM6GD.5.start", "localSecond" : "bdgdr4aIM6GD.4.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi5", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "bdgdr4aIM6GD.7.end", "localSecond" : "bdgdr4aIM6GD.0.start", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi6", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "bdgdr4aIM6GD.2.start", "localSecond" : "bdgdr4aIM6GD.1.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "bdgdr4aIM6GD.coi7", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "bdgdr4aIM6GD.3.start", "localSecond" : "bdgdr4aIM6GD.2.end", "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var UYBGMwovFVGLaw_query;
                        UYBGMwovFVGLaw_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var FuytnvfKrcfjow_query;
                        FuytnvfKrcfjow_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.distance", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([qCoEdge(UYBGMwovFVGLaw_query, FuytnvfKrcfjow_query)]), "localSecond" : "bdgdr4aIM6GD.7", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5, "labelDistance" : 5.000000000000005E-5 * meter, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var lxTCeaMlUfPixI_query;
                        lxTCeaMlUfPixI_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var jRknKCUjnFIBag_query;
                        jRknKCUjnFIBag_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var rDoXYmrnBSnKuL_query;
                        rDoXYmrnBSnKuL_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var yWFxGLlXvEICdS_query;
                        yWFxGLlXvEICdS_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$gXTGDbRH7shaR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.6.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "1", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.6", "externalMaster" : qUnion([qCoEdge(lxTCeaMlUfPixI_query, jRknKCUjnFIBag_query)]), "externalSecond" : qUnion([qCoEdge(rDoXYmrnBSnKuL_query, yWFxGLlXvEICdS_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var WoQrfSzCGjpyjz_query;
                        WoQrfSzCGjpyjz_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var ppCaGmASTuwAgy_query;
                        ppCaGmASTuwAgy_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var HTqbvDDqnGjNJb_query;
                        HTqbvDDqnGjNJb_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var QHxDYXYAWJsLnh_query;
                        QHxDYXYAWJsLnh_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$xVGYVIolSSXgR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.0.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "2", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.0", "externalMaster" : qUnion([qCoEdge(WoQrfSzCGjpyjz_query, ppCaGmASTuwAgy_query)]), "externalSecond" : qUnion([qCoEdge(HTqbvDDqnGjNJb_query, QHxDYXYAWJsLnh_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var RlqnuEtTuXIVnR_query;
                        RlqnuEtTuXIVnR_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var tilDRuDilcQjvO_query;
                        tilDRuDilcQjvO_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var xvsRjrALeHgeAu_query;
                        xvsRjrALeHgeAu_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var hExSPqupxPUBpO_query;
                        hExSPqupxPUBpO_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$J0WIag7XvmHxR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.5.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "3", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.5", "externalMaster" : qUnion([qCoEdge(RlqnuEtTuXIVnR_query, tilDRuDilcQjvO_query)]), "externalSecond" : qUnion([qCoEdge(xvsRjrALeHgeAu_query, hExSPqupxPUBpO_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var SQuvNkesvwiFqT_query;
                        SQuvNkesvwiFqT_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var sztEaTvkYBkule_query;
                        sztEaTvkYBkule_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var SXSDlXNdAOegHb_query;
                        SXSDlXNdAOegHb_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var EuARYPUSnYlIBW_query;
                        EuARYPUSnYlIBW_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$Bf8qWoRjU2PNR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.1.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "4", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.1", "externalMaster" : qUnion([qCoEdge(SQuvNkesvwiFqT_query, sztEaTvkYBkule_query)]), "externalSecond" : qUnion([qCoEdge(SXSDlXNdAOegHb_query, EuARYPUSnYlIBW_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var CoikNirNQTIuoC_query;
                        CoikNirNQTIuoC_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var XeofpcmMLtPsag_query;
                        XeofpcmMLtPsag_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var hEldijeSwrdlhH_query;
                        hEldijeSwrdlhH_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var ONTwpwddvYYBcz_query;
                        ONTwpwddvYYBcz_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$SFTBtL5wZ3umR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.2.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "5", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.2", "externalMaster" : qUnion([qCoEdge(CoikNirNQTIuoC_query, XeofpcmMLtPsag_query)]), "externalSecond" : qUnion([qCoEdge(hEldijeSwrdlhH_query, ONTwpwddvYYBcz_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var GKnopkDbaUyoRO_query;
                        GKnopkDbaUyoRO_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var WZOAeYSghTLFXF_query;
                        WZOAeYSghTLFXF_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var fJLlNXxrnzQYba_query;
                        fJLlNXxrnzQYba_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var aNVuWaqYGywUNq_query;
                        aNVuWaqYGywUNq_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$sgzTTOalqJpXR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.4.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "6", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.4", "externalMaster" : qUnion([qCoEdge(GKnopkDbaUyoRO_query, WZOAeYSghTLFXF_query)]), "externalSecond" : qUnion([qCoEdge(fJLlNXxrnzQYba_query, aNVuWaqYGywUNq_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        var wZMyuBdDCzwdgZ_query;
                        wZMyuBdDCzwdgZ_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var FJgiDtkxIElhHd_query;
                        FJgiDtkxIElhHd_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        var MJUJmMIcyXcKgE_query;
                        MJUJmMIcyXcKgE_query=qCompressed(1.0,"&2a0$eJydkttvgjAUxv+Z7lFDUUQfAbl0XsDTztuLAVqxc4gCXvjvh7qYLVuyxJemPd/3/c45SV9MDU2OIq9GGsUq4rII00gmx7CU2a4flqGBR+pvhVV7QbuI+YE/9N1FfRW7UpZSFEbHUC2lpkWIi1yeBHfyLL1VwrupuobNENmPB20ju+/adWQjizLLqy+8BbbBiD+uhWwv8ltnwk0VEW5ginGzg5zlRMk6p4sWqMeiO1jhs8yFv6c9dLhudQNxRAc2s7yVPWaELahAxVaU8eY+AOE0Rts8WOsL7zRzFA806IAOXehZcd2mwZs6kuk+l7sSYqojMgqAjFm/ge+bQvt2PlIQQQwcRI1N5sztR+DpxSb8ZsBq7cAtwNq/hFdlRsJEn59S7/IcgTrMLIfaedk6ps8RzHX3MMvg/U0Nxs8RLlN3MSXZB6Xz5E8CaJZe/wLHsOyf2ieHwM5r",id);
                        var qOCPQqPPGEtROv_query;
                        qOCPQqPPGEtROv_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$egLjlvTTe9GmR1R2R3R4R5C8A1S-9.7$imprintR8S7$IMPRINT",id);
                        skConstraint(sketch, "bdgdr4aIM6GD.3.offset", { "constraintType" : ConstraintType.OFFSET, "index" : "7", "name" : "", "localOffset" : "bdgdr4aIM6GD.7", "localSecondOffset" : "bdgdr4aIM6GD.3", "externalMaster" : qUnion([qCoEdge(wZMyuBdDCzwdgZ_query, FJgiDtkxIElhHd_query)]), "externalSecond" : qUnion([qCoEdge(MJUJmMIcyXcKgE_query, qOCPQqPPGEtROv_query)]), "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "halfSpace2" : DimensionHalfSpace.LEFT, "halfSpace3" : DimensionHalfSpace.RIGHT, "sketchToolType" : SketchToolType.OFFSET });
                    }
                    {
                        skConstraint(sketch, "Zti4BEyqms02.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "Zti4BEyqms02.start", "localSecond" : "bdgdr4aIM6GD.0.start" });
                    }
                    {
                        skConstraint(sketch, "Zti4BEyqms02.endSnap0", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "Zti4BEyqms02", "localSecond" : "bdgdr4aIM6GD.0" });
                    }
                    {
                        skConstraint(sketch, "lg095UfYexlp.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "lg095UfYexlp.start", "localSecond" : "Zti4BEyqms02.end" });
                    }
                    {
                        skConstraint(sketch, "lg095UfYexlp.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "lg095UfYexlp" });
                    }
                    {
                        skConstraint(sketch, "2YRUDRRgmKAs.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "2YRUDRRgmKAs.start", "localSecond" : "lg095UfYexlp.end" });
                    }
                    {
                        skConstraint(sketch, "2YRUDRRgmKAs.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "2YRUDRRgmKAs.end", "localSecond" : "bdgdr4aIM6GD.6" });
                    }
                    {
                        skConstraint(sketch, "8W7nYFUjyqX9", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "2YRUDRRgmKAs" });
                    }
                    {
                        skConstraint(sketch, "BDvBb5XsOcVD", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "lg095UfYexlp", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.8053198133260354, "labelDistance" : 5.977678696467737E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "4uwn2yJOgGjY", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "Zti4BEyqms02", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "alignment" : DimensionAlignment.ANTI_ALIGNED, "labelRatio" : 0.40286582304140367, "labelDistance" : 0.0010119051138160664 * meter });
                    }
                    {
                        skConstraint(sketch, "5rM1Ie2JSsoI.startSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "5rM1Ie2JSsoI.start", "localSecond" : "bdgdr4aIM6GD.3.end" });
                    }
                    {
                        skConstraint(sketch, "5rM1Ie2JSsoI.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "2", "name" : "", "localFirst" : "5rM1Ie2JSsoI" });
                    }
                    {
                        skConstraint(sketch, "SXlQ4h5kGTrr.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "14", "name" : "", "localFirst" : "SXlQ4h5kGTrr.start", "localSecond" : "5rM1Ie2JSsoI.end" });
                    }
                    {
                        skConstraint(sketch, "SXlQ4h5kGTrr.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "SXlQ4h5kGTrr" });
                    }
                    {
                        skConstraint(sketch, "eGwrXlztQ96Y.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "15", "name" : "", "localFirst" : "eGwrXlztQ96Y.start", "localSecond" : "SXlQ4h5kGTrr.end" });
                    }
                    {
                        skConstraint(sketch, "eGwrXlztQ96Y.endSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "16", "name" : "", "localFirst" : "eGwrXlztQ96Y.end", "localSecond" : "bdgdr4aIM6GD.3" });
                    }
                    {
                        skConstraint(sketch, "eGwrXlztQ96Y.endSnap1", { "constraintType" : ConstraintType.VERTICAL, "index" : "3", "name" : "", "localFirst" : "eGwrXlztQ96Y" });
                    }
                    {
                        skConstraint(sketch, "brRrtiSb6ibX", { "constraintType" : ConstraintType.LENGTH, "index" : "3", "name" : "", "localFirst" : "SXlQ4h5kGTrr", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -2.684449261880842, "labelDistance" : -0.001931259135886384 * meter });
                    }
                    {
                        skConstraint(sketch, "BF7xRs7hvvUa", { "constraintType" : ConstraintType.LENGTH, "index" : "4", "name" : "", "localFirst" : "5rM1Ie2JSsoI", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(13 * millimeter), 'expression' : "13 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3919903103995848, "labelDistance" : 0.0038569259082612516 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFNrDn0raUUo4Nmq_1);
                    skSolve(sketch);
                }
            };
        try(features.FNrDn0raUUo4Nmq_1(id));
        features.FOx63Sb8RkaVwcw_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ctnXRctlWsCYiz_query;
                    ctnXRctlWsCYiz_query = qSketchRegion(id + "FNrDn0raUUo4Nmq_1", true);
                    var ZdjFdWBWkFaGtx_query;
                    ZdjFdWBWkFaGtx_query=qCompressed(1.0,"&506$eJyNk9t2ojAUhl8mc6mLhINwCQjKiGATapdzw0JIC1MxGOKBPv1E7MG2085cwMLs0/f/O/5wdHCzp7ybG2QNCsqrAy18zmpXmesEIlBUbVavq4d9Jiq2HWcis+EcfY4kXUMJVEGMg0kQ2WE69hZeNPYid0UswHj1UG2zTWtrfeMM0K2oRHeucjLgvf4gGvDGE0+ylFUrGL8cmsDFnp0EcSQDrKG8HxkUDgJBYUMC4dAA/vGwK+7tU3c4kOqnkyrHitO4kdN3Z4F9owKQmZe409SLkiBZEQraRyry8gIQFCSXjW58duiM9cy8jfCaCXExA+vYwCNsYguvcY4LTMkAqkMVCNZ8E9fAht6LbxJ0IL0pBdbdkRTvxOPVJcnNL8Is4J8sz+JbrZ6w8hCFqcIa7yT4vqA4l06SO2+RpH0hPO8GI+lXEi/iMJ6s5GfvdEVb25AUBoYYWs/DfNv1zsPICFQtERkXvoSDuWwrHbcX6TmhR1f693N7rGLNRu8lvdAOKPCdqLmtRzvzVxsXOzNVnsXmIDRmVTd9MJud1WCoyGoE35ePgD+LRrdLucX9XanF8xSyhhwpba6k9tgfagfIGo6kV2vGNjTbssa5fMgyDbjxYvV/MjAyXmlPgdnVT3pEuDV9T4tRIbMQvT5SoTxS0acBKlb1r2c8/TY8bu0TOzCXGGp/cUSun5udoods4cvFP/aOuGVW31Pee+KE8m/2tqmPs7GaY2hck2pnUg1dLsNVtvb1Ri3F6LDhWqu6LM1pCl/4hwOogfGmdsycC+Jm5QelmvVy0VVL5hrg+7j5j3gG3nQglFwxQgmJlpF+rJToqC/vplEPiVRZALPre6LS4QAV8qFA2qcDsgiD5A+HGn4I",id);
                    annotation { "Feature Name" : "Extrude 5" }
                    extrude(context, id + "FOx63Sb8RkaVwcw_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ctnXRctlWsCYiz_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.THROUGH_ALL, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : true, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(0.2 * millimeter), 'expression' : "0.2 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([ZdjFdWBWkFaGtx_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FOx63Sb8RkaVwcw_1(id));
        features.FIfqiTEh7JlEh0D_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SccbFOKTTogSTg_query;
                    SccbFOKTTogSTg_query=qCompressed(1.0,"&2c0$eJx9Ultz4iAU/jNnH3UkFzWPSEhNq9FCtl2fMpjQhmokRaz13y+J2512d6YPYQLnfLcDP2Yh3J+kuSxDvoVKGvUmq8ToBntktAzZyK1jjjyo1FE0W/V8ElbpQyyswGjp/V/JL63kyIcVS2/SDC+KmK5pFtOMbHgE2qhndRD7Iw46ei5AHqyylw41E0D/bngANL6hzlOtjlab6+EUCKM4T1eZK+hWml4yrWYepBVGHKHhGJJoNL6wMYk2TV1P5wU6KyNXrVN/7YL2RBXwO5qTeUGzPM03XMJxJ21ZXw2kFS8dUbxvZtPSWE5EvdXW6qYfScjGbMKmLGJbVrKKST5A/tAHq9tv6gHs5ZP9piEEN5vaspBMXPgEE9o18QmoI7fC2JxFpLxmjCDxHrLwrEbZOXx4nGcF0i19t+ZUSVZ2U8LromcIGRJXrR47QHI4cfCt1nspDrqdXX8cKACyWm96f6i7WeYxnwUYfXX84WAgISlfmt101+5+2fv4bV+gP1lKaIOFeb09t+eK//zXQYdFT5AEkaYnv37BmC9u7zqwewv8ka7zD+OfFQdeNBx4nvt8cJ0RpFlOGack/w2ZMtsG",id);
                    annotation { "Feature Name" : "Chamfer 2" }
                    chamfer(context, id + "FIfqiTEh7JlEh0D_1", { "entities" : qUnion([SccbFOKTTogSTg_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.6 * millimeter), 'expression' : "0.6 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FIfqiTEh7JlEh0D_1(id));
        features.FpyaB8JtauozN9H_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var oOkgIqDIcoJKzE_query;
                    oOkgIqDIcoJKzE_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HC0M5R4R5R6R7R8RaRbRcRdSc$gXTGDbRH7shaR4R5R6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var JcmwwHwmjLWpIl_query;
                    JcmwwHwmjLWpIl_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$Bf8qWoRjU2PNC0M5R4R5R6R7R8RaRbRcRdSc$xVGYVIolSSXgR4R5R6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var FtgmkGHXjUbNwG_query;
                    FtgmkGHXjUbNwG_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$krPf7YHvWF0HC0M5R4R5R6R7R8RaRbRcRdSc$xVGYVIolSSXgR4R5R6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var yzfdRCgReKdZGc_query;
                    yzfdRCgReKdZGc_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$J0WIag7XvmHxC0M5R4R5R6R7R8RaRbRcRdSc$sgzTTOalqJpXR4R5R6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var KesNHEeTthdDUg_query;
                    KesNHEeTthdDUg_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$sgzTTOalqJpXC0M5R4R5R6R7R8RaRbRcRdSc$egLjlvTTe9GmR4R5R6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 8" }
                    fillet(context, id + "FpyaB8JtauozN9H_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([oOkgIqDIcoJKzE_query, JcmwwHwmjLWpIl_query, FtgmkGHXjUbNwG_query, yzfdRCgReKdZGc_query, KesNHEeTthdDUg_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialEntity" : qUnion([]), "startPartialOffset" : 5.0 * millimeter, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialEntity" : qUnion([]), "endPartialOffset" : 5.0 * millimeter, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FpyaB8JtauozN9H_1(id));
        features.F4u08UkF8pxDVCK_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qWExXxXbAvaUDH_query;
                    qWExXxXbAvaUDH_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD0C0M5R5R6R7R8R9RbRcRdReS-13.1$1R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var BSaNvzFZjfJFUk_query;
                    BSaNvzFZjfJFUk_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD1C0M5R5R6R7R8R9RbRcRdReS-13.1$2R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var LMVAFzDMXrkJId_query;
                    LMVAFzDMXrkJId_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD2C0M5R5R6R7R8R9RbRcRdReS-13.1$3R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var zipXVDjLegJhQy_query;
                    zipXVDjLegJhQy_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD3C0M5R5R6R7R8R9RbRcRdReS-13.1$4R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var KbNlXkAFvdBSRg_query;
                    KbNlXkAFvdBSRg_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD4C0M5R5R6R7R8R9RbRcRdReS-13.1$5R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var fqqNKFuoxgsLWQ_query;
                    fqqNKFuoxgsLWQ_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD6C0M5R5R6R7R8R9RbRcRdReS-13.1$7R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    var ZyglVMjUnkfgjq_query;
                    ZyglVMjUnkfgjq_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD0C0M5R5R6R7R8R9RbRcRdReS-13.1$7R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 9" }
                    fillet(context, id + "F4u08UkF8pxDVCK_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([qWExXxXbAvaUDH_query, BSaNvzFZjfJFUk_query, LMVAFzDMXrkJId_query, zipXVDjLegJhQy_query, KbNlXkAFvdBSRg_query, fqqNKFuoxgsLWQ_query, ZyglVMjUnkfgjq_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "secondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialEntity" : qUnion([]), "startPartialOffset" : 5.0 * millimeter, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialEntity" : qUnion([]), "endPartialOffset" : 5.0 * millimeter, "useTrimmedFirstBound" : false, "useTrimmedSecondBound" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.F4u08UkF8pxDVCK_1(id));
        features.Fuu1t4zdMyGownL_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dQNdglTEyNKYnI_query;
                    dQNdglTEyNKYnI_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$gXTGDbRH7shaC0M5R4R5R6R7R8RaRbRcRdSc$J0WIag7XvmHxR4R5R6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 14" }
                    fillet(context, id + "Fuu1t4zdMyGownL_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([dQNdglTEyNKYnI_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.Fuu1t4zdMyGownL_1(id));
        features.FjBTvAzrUSS1bHe_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var TyVZXXQxHyfuEb_query;
                    TyVZXXQxHyfuEb_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD5C0M5R5R6R7R8R9RbRcRdReS-13.1$6R5R6R7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_EDGER5R6R7R8R9CcA1S-18.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Fillet 15" }
                    fillet(context, id + "FjBTvAzrUSS1bHe_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([TyVZXXQxHyfuEb_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.7 * millimeter), 'expression' : "0.7 mm" }.value, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FjBTvAzrUSS1bHe_1(id));
        features.FQTQunaFh20p9h1_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var iigDoYQwSazbPI_query;
                    iigDoYQwSazbPI_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FCXHSFFoqb9uMdz_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "hot-swap-top" }
                    cPlane(context, id + "FQTQunaFh20p9h1_1", { "entities" : qUnion([iigDoYQwSazbPI_query]), "cplaneType" : CPlaneType.OFFSET, "offset" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FQTQunaFh20p9h1_1(id));
        features.Fiksb0b5PWYo9f8_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFiksb0b5PWYo9f8_1 = { "jWuQCp8NT90x" : [5.481349037169609E-4, -0.005277779764442456, 0.9889363528682976, 0.14834045293024456, -0.003183354413644675, 0.0038949575320101687], "i6FcteOqyRva" : [9.0E-4, -0.0052250000000000005, 1.0, 0.0, 2.500000000000001E-5, -1.0] };
                    {
                    }
                    var FrvHVmIJAsDDrX_query;
                    FrvHVmIJAsDDrX_query=qCompressed(1.0,"&235$eJx9kMluwjAQhl9megThkAWOWRwatUmoHSpxipzYAguIg2MKvH2zSL1U4mb7m3/xvAUOfN2EfqYOrYALLX8Ej7W6hIvUpcgCLjt2qeThxoxUTcQM81Fq/SfFsxUULSEnySbJ/M8ywlucRTgL93QNSsuDbNi5893e2KEMRGOkeQ6qgAH+u1AbcLTBfZej7IzS0+MKQoL9IsmzHqhW6DEy4YEFCfcRRWjuQpzpqFlottspO7tcS3SXWuRtn34dPjgacaAfuAjfS5wVSbGnArqTMPVxKpBwWs8RVPzAtc2S1N1Ei6EucYhLPLIia1KRmnAi6Awt+0n0klovqfOSui+pR5zQ61cV+yEeBqgHsqOGaVOQdVhPG1lDnD/cJa1W5MS+7/W9RKrFD6NvXJB62Km/LUcHhyAx5YzamWXNvV5eKXUWrFFtMB16kQ1hvt3/AplEsJQ=",id);
                    annotation { "Feature Name" : "Sketch 10" }
                    var sketch = newSketch(context, id + "Fiksb0b5PWYo9f8_1", { "sketchPlane" : qUnion([FrvHVmIJAsDDrX_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "jWuQCp8NT90x", { "construction" : true, "index" : "1" });
                    skCircle(sketch, "i6FcteOqyRva", { "construction" : false, "index" : "1" });
                    {
                        var jVxRAMbfRyhkhD_query;
                        jVxRAMbfRyhkhD_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$3toV5mC8pmYhcenter",id);
                        skConstraint(sketch, "PKWlTf3xWBDK", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "externalFirst" : qUnion([jVxRAMbfRyhkhD_query]), "localSecond" : "jWuQCp8NT90x.end" });
                    }
                    {
                        var oigpiiShcxVXJO_query;
                        oigpiiShcxVXJO_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9yBnESDv2zbNcenter",id);
                        skConstraint(sketch, "TyIIWijkpZXX", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "externalFirst" : qUnion([oigpiiShcxVXJO_query]), "localSecond" : "jWuQCp8NT90x.start" });
                    }
                    {
                        skConstraint(sketch, "i6FcteOqyRva.centerSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "i6FcteOqyRva.center", "localEntity2" : "jWuQCp8NT90x" });
                    }
                    {
                        skConstraint(sketch, "HMO0ovOcwQcJ", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "i6FcteOqyRva", "length" : { 'value' : try(0.05 * millimeter), 'expression' : "0.05 mm" }.value, "labelRatio" : 2.0195759281075327, "labelAngle" : 1.072741003463128 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFiksb0b5PWYo9f8_1);
                    skSolve(sketch);
                }
            };
        try(features.Fiksb0b5PWYo9f8_1(id));
        features.FDfuH9nc5iquvae_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var WqRVOMwmsYkkwz_query;
                    WqRVOMwmsYkkwz_query = qSketchRegion(id + "Fiksb0b5PWYo9f8_1", true);
                    var bZnrIgRQqNvCsG_query;
                    bZnrIgRQqNvCsG_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 9" }
                    extrude(context, id + "FDfuH9nc5iquvae_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([WqRVOMwmsYkkwz_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : true, "depth" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([bZnrIgRQqNvCsG_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.FDfuH9nc5iquvae_1(id));
        features.FcYg91XDavG1PJv_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFcYg91XDavG1PJv_1 = { "fvluL5bwulbF.bottom" : [-0.003926757001229378, -0.00735, 1.0, 0.0, -0.0035732429987706217, 0.003426757001229379], "fvluL5bwulbF.top" : [-0.003926757001229378, -0.010349999999999998, 1.0, 0.0, -0.0035732429987706217, 0.003426757001229379], "fvluL5bwulbF.left" : [-0.0075, -0.00885, 0.0, -1.0, -0.0015000000000000005, 0.0014999999999999979], "fvluL5bwulbF.right" : [-4.999999999999991E-4, -0.00885, -1.232595164407831E-32, -1.0, -0.0015000000000000022, 0.0014999999999999979], "EjwxwyvvQZP1.bottom" : [-0.00415611790609546, -0.00735, 1.0, 0.0, -0.00334388209390454, 0.0036561179060954625], "EjwxwyvvQZP1.top" : [-0.004156117906095461, -0.00435, 1.0, 0.0, -0.00334388209390454, 0.003656117906095462], "EjwxwyvvQZP1.left" : [-0.0075, -0.006418915654718875, 0.0, 1.0, -9.310843452811244E-4, 0.0020689156547188756], "EjwxwyvvQZP1.right" : [-4.999999999999975E-4, -0.006418915654718875, -1.8369701987210297E-16, 1.0, -9.310843452811227E-4, 0.0020689156547188756] };
                    {
                    }
                    var CkWBHwzJXAfxfp_query;
                    CkWBHwzJXAfxfp_query=qCompressed(1.0,"&235$eJx9kMluwjAQhl9megThkAWOWRwatUmoHSpxipzYAguIg2MKvH2zSL1U4mb7m3/xvAUOfN2EfqYOrYALLX8Ej7W6hIvUpcgCLjt2qeThxoxUTcQM81Fq/SfFsxUULSEnySbJ/M8ywlucRTgL93QNSsuDbNi5893e2KEMRGOkeQ6qgAH+u1AbcLTBfZej7IzS0+MKQoL9IsmzHqhW6DEy4YEFCfcRRWjuQpzpqFlottspO7tcS3SXWuRtn34dPjgacaAfuAjfS5wVSbGnArqTMPVxKpBwWs8RVPzAtc2S1N1Ei6EucYhLPLIia1KRmnAi6Awt+0n0klovqfOSui+pR5zQ61cV+yEeBqgHsqOGaVOQdVhPG1lDnD/cJa1W5MS+7/W9RKrFD6NvXJB62Km/LUcHhyAx5YzamWXNvV5eKXUWrFFtMB16kQ1hvt3/AplEsJQ=",id);
                    annotation { "Feature Name" : "Sketch 11" }
                    var sketch = newSketch(context, id + "FcYg91XDavG1PJv_1", { "sketchPlane" : qUnion([CkWBHwzJXAfxfp_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skLineSegment(sketch, "fvluL5bwulbF.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "fvluL5bwulbF.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "fvluL5bwulbF.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "fvluL5bwulbF.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "EjwxwyvvQZP1.bottom", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "EjwxwyvvQZP1.top", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "EjwxwyvvQZP1.left", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "EjwxwyvvQZP1.right", { "construction" : false, "index" : "8" });
                    {
                        var OOMdMOPrwYAmuA_query;
                        OOMdMOPrwYAmuA_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD7R5R6R7R8S7$isStartTR9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                        skConstraint(sketch, "fvluL5bwulbF.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "fvluL5bwulbF.bottom.start", "externalSecond" : qUnion([OOMdMOPrwYAmuA_query]) });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "fvluL5bwulbF.top", "localSecond" : "fvluL5bwulbF.left" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "fvluL5bwulbF.bottom", "localSecond" : "fvluL5bwulbF.top" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "fvluL5bwulbF.left", "localSecond" : "fvluL5bwulbF.right" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "fvluL5bwulbF.top" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "fvluL5bwulbF.bottom.start", "localSecond" : "fvluL5bwulbF.left.start" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "fvluL5bwulbF.bottom.end", "localSecond" : "fvluL5bwulbF.right.start" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "fvluL5bwulbF.top.start", "localSecond" : "fvluL5bwulbF.left.end" });
                    }
                    {
                        skConstraint(sketch, "fvluL5bwulbF.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "fvluL5bwulbF.top.end", "localSecond" : "fvluL5bwulbF.right.end" });
                    }
                    {
                        skConstraint(sketch, "wY421E7N3AdT", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "fvluL5bwulbF.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.371655963283071, "labelDistance" : 0.008546930272132158 * meter });
                    }
                    {
                        skConstraint(sketch, "sv0Pl8YGH30M", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "fvluL5bwulbF.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -1.6393968189657886, "labelDistance" : -0.003148559859395027 * meter });
                    }
                    {
                        var jtFcUVZseozqSI_query;
                        jtFcUVZseozqSI_query=qCompressed(1.0,"&235$eJx9kMluwjAQhl9megThkAWOWRwatUmoHSpxipzYAguIg2MKvH2zSL1U4mb7m3/xvAUOfN2EfqYOrYALLX8Ej7W6hIvUpcgCLjt2qeThxoxUTcQM81Fq/SfFsxUULSEnySbJ/M8ywlucRTgL93QNSsuDbNi5893e2KEMRGOkeQ6qgAH+u1AbcLTBfZej7IzS0+MKQoL9IsmzHqhW6DEy4YEFCfcRRWjuQpzpqFlottspO7tcS3SXWuRtn34dPjgacaAfuAjfS5wVSbGnArqTMPVxKpBwWs8RVPzAtc2S1N1Ei6EucYhLPLIia1KRmnAi6Awt+0n0klovqfOSui+pR5zQ61cV+yEeBqgHsqOGaVOQdVhPG1lDnD/cJa1W5MS+7/W9RKrFD6NvXJB62Km/LUcHhyAx5YzamWXNvV5eKXUWrFFtMB16kQ1hvt3/AplEsJQ=",id);
                        var qGeWXBjaqrPscv_query;
                        qGeWXBjaqrPscv_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD0R5R6R7R8S7$isStartTR9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                        skConstraint(sketch, "YPRLQ7LfPRPp", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([qCoEdge(jtFcUVZseozqSI_query, qGeWXBjaqrPscv_query)]), "localSecond" : "fvluL5bwulbF.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -5.057379559215821, "labelDistance" : -8.343922689557064E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.firstSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "EjwxwyvvQZP1.bottom.start", "localSecond" : "fvluL5bwulbF.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "EjwxwyvvQZP1.top", "localSecond" : "EjwxwyvvQZP1.left" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "3", "name" : "", "localFirst" : "EjwxwyvvQZP1.bottom", "localSecond" : "EjwxwyvvQZP1.top" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "4", "name" : "", "localFirst" : "EjwxwyvvQZP1.left", "localSecond" : "EjwxwyvvQZP1.right" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "EjwxwyvvQZP1.top" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "EjwxwyvvQZP1.bottom.start", "localSecond" : "EjwxwyvvQZP1.left.start" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "EjwxwyvvQZP1.bottom.end", "localSecond" : "EjwxwyvvQZP1.right.start" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "EjwxwyvvQZP1.top.start", "localSecond" : "EjwxwyvvQZP1.left.end" });
                    }
                    {
                        skConstraint(sketch, "EjwxwyvvQZP1.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "10", "name" : "", "localFirst" : "EjwxwyvvQZP1.top.end", "localSecond" : "EjwxwyvvQZP1.right.end" });
                    }
                    {
                        skConstraint(sketch, "cYwDarXZKkhB.0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "11", "name" : "", "localFirst" : "fvluL5bwulbF.bottom", "localSecond" : "EjwxwyvvQZP1.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "cYwDarXZKkhB.1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "12", "name" : "", "localFirst" : "fvluL5bwulbF.bottom", "localSecond" : "fvluL5bwulbF.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "sSR2AFkAMA28", { "constraintType" : ConstraintType.COINCIDENT, "index" : "13", "name" : "", "localFirst" : "EjwxwyvvQZP1.bottom.end", "localSecond" : "fvluL5bwulbF.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "UAWDCzJK077q", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "EjwxwyvvQZP1.left", "localSecond" : "fvluL5bwulbF.left" });
                    }
                    skSetInitialGuess(sketch, initialGuessFcYg91XDavG1PJv_1);
                    skSolve(sketch);
                }
            };
        try(features.FcYg91XDavG1PJv_1(id));
        features.FdrqE3di48RAmx3_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFdrqE3di48RAmx3_1 = { "V49Z4vaUYrBQ" : [0.008, 0.002700000000000002, 1.0, 0.0, 0.0015, -1.0] };
                    {
                    }
                    var CtKBCVfzwhePrI_query;
                    CtKBCVfzwhePrI_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$SjcMmALKAv3cR4C6S4$FACER6R7R8CbA1S11.9$FPbpPOnoysF3nj4_1opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Sketch 12" }
                    var sketch = newSketch(context, id + "FdrqE3di48RAmx3_1", { "sketchPlane" : qUnion([CtKBCVfzwhePrI_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                    skCircle(sketch, "V49Z4vaUYrBQ", { "construction" : false, "index" : "1" });
                    {
                        var SKGQMpdphNiUzJ_query;
                        SKGQMpdphNiUzJ_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FZQ0o6vx5P2us8K_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$SjcMmALKAv3c",id);
                        skConstraint(sketch, "I8gn0Wf0pkIO", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([SKGQMpdphNiUzJ_query]), "localSecond" : "V49Z4vaUYrBQ.center", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "labelRatio" : 0.39623092821578554, "labelDistance" : 0.003884450929345161 * meter });
                    }
                    {
                        skConstraint(sketch, "O0qWTfebfRKt", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "V49Z4vaUYrBQ", "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "labelRatio" : 8.236914817643273, "labelAngle" : -0.08640706876040448 * radian });
                    }
                    {
                        var rogDIGhduJFKtI_query;
                        rogDIGhduJFKtI_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "E0A4qGjDDNkM", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "externalFirst" : qUnion([rogDIGhduJFKtI_query]), "localSecond" : "V49Z4vaUYrBQ.center", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(8 * millimeter), 'expression' : "8 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.6157555923492763, "labelDistance" : 0.0017995374384432565 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFdrqE3di48RAmx3_1);
                    skSolve(sketch);
                }
            };
        try(features.FdrqE3di48RAmx3_1(id));
        features.FiA6KPYhIZ3ObK1_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var rESajBWeKvEufP_query;
                    rESajBWeKvEufP_query=qCompressed(1.0,"&23a$eJxlUUlvozAU/jOeY6uYQICjAdO6bQh5ZtTlghzsaZwFE5a0+fdjgmakticvT9/6fkUeWg+qvSx9vkFStfqsZNqaI3Hi2dLj2EFSd+K40e+D6LWpE9ELgpfOz0lxaRTHc7QCdscy8lQmNKdZQrP4lYfItPpd1+LQEXwlFkjVve4vIyoSiP5/cBfR5I5aN1vd9aadPgMUAyUFW2V2YBrVXiWZjBzEJMEc49sFSqvdcR/sm/1Lv07OhxJ/6FatGqt+GiNeiSTij7SI70uaFax45Qp1e9VX28kAk7xCqSEnzMTs/kApeLFvHaUkpuBDAGFcTWohSt3Q0GG+3RHCnx4eS2wa+tm3g1RQ2Xj8meZFOQLHvIDH0sCBObhTA+DB4ivljULp23pmFudPL3eGLrCcUIEEZU1Ff4LTs4HdbyfPLBS737DYxs83Tb6qzaVL5/XOvYKx/0+Ze3YzCQV7mtYuOpl9c3CDq1vf5toYc1CiNk00XWyaELGssFAaF7aMTkuVOH8BFIK0Hw==",id);
                    var tAFUrMhAubXxaU_query;
                    tAFUrMhAubXxaU_query=qCompressed(1.0,"&23b$eJxlUUlvozAU/jOeY6uYQICjAdO6bQh5ZtTlghzsaZwFE5a0+fdjgmakticvT9/6fkUeWg+qvSx9vkFStfqsZNqaI3Hi2dLj2EFSd+K40e+D6LWpE9ELgpfOz0lxaRTHc7QCdscy8lQmNKdZQrP4lYfItPpd1+LQEXwlFkjVve4vIyoSiP5/cBfR5I5aN1vd9aadPgMUAyUFW2V2YBrVXiWZjBzEJMEc49sFSqvdcR/sm/1Lv07OhxJ/6FatGqt+GiNeiSTij7SI70uaFax45Qp1e9VX28kAk7xCqSEnzMTs/kApeLFvHaUkpuBDAGFcTWohSt3Q0GG+3RHCnx4eS2wa+tm3g1RQ2Xj8meZFOQLHvIDH0sCBObhTA+DB4ivljULp23pmFudPL3eGLrCcUIEEZU1Ff4LTs4HdbyfPLBS737DYxs83Tb6qzaVL5/XOvYKx/0+Ze3YzCQV7mtYuOsHfHNzg6ta3uTbGHJSoTRNNF5smRCwrLJTGhS2j0zais/gLyUG0ZA==",id);
                    var xwjNXikPyCJSGK_query;
                    xwjNXikPyCJSGK_query=qCompressed(1.0,"&23a$eJxlUclymzAYfhn1GI/FYsxRgEhJbIwlddrkwmCkieUFKULY8dtHmElnmp60/POt/48kBNtBmNs6ojvAhZEXwXOjzshL5+uQQg9w2TfnnXwbGitVlzW2QXDt/T9hNy0o9MGGFI9FiVZ1hitcZrhMX2gMlJFvsmtOPYJ34gaIzkp7G1FJA/DfBw0Azh6xc7OXvVVm+lyClGDEik3pBkoLc5cseOKBgiNIIZwtQN4ezsflUR//2G12OdXwKo3YaKf+Pka8E3FAnzFLf9a4ZAV7oQL0R2Hb/WSg4LQFOliZ96ervnL6i4Rp5BzlKMUkIksSp+2kFoM8iBUe/P0BIbp6eq6h0vjDmoEL0rp49DeuWD0Cx7wEjqURj/gkmBogIVn8S/kgQP66navF5SOsvKFfOk7SEk6EM0VzlthVeH31h7ODwuAbFrr41U5Xm07d+tzvDsEdDKMvZRq6zWSYuFMZt+hs/s3BA2xnkcu1U+okmk7pZLq4NDEoSuagOGWujF5ykcFPDiS1Bw==",id);
                    var WorvqAywPnNVRD_query;
                    WorvqAywPnNVRD_query=qCompressed(1.0,"&23a$eJxlUdtSozAYfpnspY7hUMplgOCiLaVJHFdvGEoyNj2QGEJr395QRmd0r3L45zv+f5IQrAdhLsuIbgAXRp4Ez406Ii+9W4YUeoDLvjlu5NvQWKm6rLENgkvv/wm7aEGhD1akuC9KtKgzXOEyw2X6QmOgjHyTXXPoEbwSN0B0VtrLiEoagL8fNAA4u8fOzVb2Vpnpcw5SghErVqUbKC3MVbLgiQcKjiCF8HYG8nZ33M/3ev/PrrPToYZnacRKO/X3MeKViAP6iFn6t8YlK9gLFaDfC9tuJwMFpy3QwcK8P5z1mdMnEqaRc5SjFJOIzEmctpNaDPIgVnjwtzuE6OLhsYZK4w9rBi5I6+LRZ1yxegSOeQkcSyMe8UkwNUBCMvtJeSNA/rq+U7PTR1h5Qz93nKQlnAhniuYssYvw/OoPRweFwS8sdPGrja5Wnbr0ud/tgisYRl/KNHSbyTBxpzJu0Rn85eAGtreRy7VR6iCaTulkurg0MShK5qA4Za6MXnKReZ8OZLUJ",id);
                    var DNoVcyPYKqfIoW_query;
                    DNoVcyPYKqfIoW_query=qCompressed(1.0,"&220$eJxlkEtzozAQhP+M9phUhMGGowCRJbExHpFKshcKI20sP5AswI9/H2GqUpXkptFUd389f0IPrXphrospWyMujDwJnhh1IE70sPAYdhCXbXVYy4++6qRq4qqrCF44vzfFVQuGJ2gJ6WOakXkZ05xmMc2idxYgZeSHbKp9S/DNuEKi6WR3HVRhhejXwFxE40dqaTay7ZQZP30UASVFuszsQmlhbpEpDx2UcoIZxvdTlNTbw87f6d1bt4pP+xKfpRFLbdOPQ8WbEUfsmRbR35JmRVq8M4HanejqzQiQclYj7c7N8emsz5y9gBfNLFFCIgoz8CGI6jEtQIkbKNpPNltC2PzpucRK00tnei6gtvXYK82LchAOfQEPRwMHJuCOFwAPpt8t7wRK/q0e1PR08XKnb33rCTVwEBYq/O8fXxVsX5w8s1Ls/tBiWz9f63zZqGubTJqtexPj2Y+cO1zfzyz9Wqm9qBqlw/FhmQOUZgUFRqPCVm4lF7HzCS2arZk=",id);
                    annotation { "Feature Name" : "Fillet 5" }
                    fillet(context, id + "FiA6KPYhIZ3ObK1_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([rESajBWeKvEufP_query, tAFUrMhAubXxaU_query, xwjNXikPyCJSGK_query, WorvqAywPnNVRD_query, DNoVcyPYKqfIoW_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.3 * millimeter), 'expression' : "0.3 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES, "nonCircularRadius" : { 'value' : try(0.3 * millimeter), 'expression' : "0.3 mm" }.value });
                }
            };
        try(features.FiA6KPYhIZ3ObK1_1(id));
        features.FoP41o49WJUtMCO_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFoP41o49WJUtMCO_1 = { "VzokCG5XUWVF" : [0.0, 0.0, 1.0, 0.0, 0.0015, -1.0] };
                    {
                    }
                    var lEnyqIPHRHDtVh_query;
                    lEnyqIPHRHDtVh_query=qCompressed(1.0,"&212$eJx1kMtugzAQRX/G3VaQ8OrSARPcJEBspDw2yAYKzgMoNpT8fUMidVNlOXPPzJ25bwsTbPuiu20sqs9ALiS7clH2TImm9phiUN/M/ivJrS2oPgcRwUscwnXqoRiFHgrdA/0ATSdKUbOLhJarbUzKQFEroW7T1IIB9FdQAyBviSgHlZCq6Z5NB7gEwQRH4V1o2qJ7WOJ8MQM4hzrV9XcL+Met1ljDaMazXjqrVP8RXRG1d/fv6Z3HohzQFUrcIEVhgpMDLYA8FyqrngfgnGbg3MVf9iEYdr4WTLcSg5jEIjZxCCOcZGSCyn2y9DgJbFmxl9CntsOstPfDNRhfQjJSPONqMV97ryF6yjZXuF7BYZ69hHB9PQfGthrH44UYrnWP0ocumjhqAyGpYp1KiOPyZ2IfwI95G0d1c5P+vD4Zqd60aFRdnxeET5nDOJ02/ALgjqtx",id);
                    annotation { "Feature Name" : "Sketch 7" }
                    var sketch = newSketch(context, id + "FoP41o49WJUtMCO_1", { "sketchPlane" : qUnion([lEnyqIPHRHDtVh_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skCircle(sketch, "VzokCG5XUWVF", { "construction" : false, "index" : "1" });
                    {
                        var XXbqIqSsBvZiIy_query;
                        XXbqIqSsBvZiIy_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "VzokCG5XUWVF.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "VzokCG5XUWVF.center", "externalSecond" : qUnion([XXbqIqSsBvZiIy_query]) });
                    }
                    {
                        skConstraint(sketch, "YgCNqYEnI8AS", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "VzokCG5XUWVF", "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "labelRatio" : 2.999478135040286, "labelAngle" : -0.3765448364037734 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFoP41o49WJUtMCO_1);
                    skSolve(sketch);
                }
            };
        try(features.FoP41o49WJUtMCO_1(id));
        features.FklAjYNdlRYXaZx_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var dfkHqXgQyThHSp_query;
                    dfkHqXgQyThHSp_query = qSketchRegion(id + "FoP41o49WJUtMCO_1", true);
                    var DGuXSknYuCJLSq_query;
                    DGuXSknYuCJLSq_query=qCompressed(1.0,"&207$eJx9UMFygjAU/JnXYx2jBuUIISrTijZh7HhiAkklUzU0xFr/vgFmeumMt7zs2923+xRjeLsqe99gXoJUVn8rubTmTMabgKMJSN2Kc6mPV+G0uSTCiQhtJv+R/N4ojqawZekqzaLXIqE7miU0IwcegrH6qC/i1EYzL4y5AHVx2t07ViyA/g18BjRZUX9LrVtn7PC5AMJolKfbzAOmUba3TGU8gVRGiCM0CmAZjoM7C0h4ONf1Yl2gm7Zq23j3ry5gLySBv9CcrAua5Wl+4AraT+WqejgglbzyQsnpHC8q6zgRdWmc68vADLOAzdmChaxkFZNM8Wc0HU3BmeYBPoOT+nAPFjD4bmrHMJn78MuI0G6Jz0G33AnrchaSasgYwnKyz/BNj7Mb3r+vswKZhv44e5WKVV1L0a7oFTBDYvDquc9IjeaeXhpzUuJimnh4eNIMyHZ3+AVPpKaW",id);
                    var pfMZRyidxOtNSL_query;
                    pfMZRyidxOtNSL_query=qCompressed(1.0,"&34a$eJx9kVt3ojAUhf9M5rEuwlUeuQShKmrCrNa+sAJEoQqhECn8+wGdmc5l6VuS85199j75Zmtgd2HNsNZIAjLWFB3LvIaXluxIa51AGWRFS8ukOF6oKHjlUkEtuJb/r0RDzQhUwAYHiyC0VrGLtih0UejsiQl4UxyLip5bSx2FNUIBq0QhhqnLpgD9vhAVIHeBRjd50Qre3B7nwMHIioJNOBZ4zZrryCCzZRBkFiQQznTgfXYf2cHqh64jxbMdS59Fwzb1OP1jingVygBZosjxYxRGQbQnDLQnJtL8ZiDISDoK7TzeDXqynH8PccKF4OXkGWtYxwaeYxMnOMUZZuQJKjMFCF4/qKvgzA7iAaCBcTe5wJpjjOE9y0ETRAxQtETQRkTYdNJbRhN4vYnMplLLBc+7cBVLvEa9aC4Zw+m0JWsbTwrT52E4fRSWsYJVS//bwC/BJwa8t53E9a7XtvKlnS9j+NNaCk7N9mDs/e7Fk/x//Mtf1PE1WrgJ9o02p/epZ+kloEfjtSv9/j7VbkSSJsJWVu4Diryn69JaLa1OSe9TQVWefHWX9/3beSQgvSIw8f5IDw/A2yb1dlPxofWU6l29xofsq+EGP8l0ZozrTzg/M1rx2r4dxqVrYI3wAv0Aas0ILA==",id);
                    var GBwsvQXrQgvnVe_query;
                    GBwsvQXrQgvnVe_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 6" }
                    extrude(context, id + "FklAjYNdlRYXaZx_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([dfkHqXgQyThHSp_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([DGuXSknYuCJLSq_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "offsetOppositeDirection" : true, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.UP_TO_SURFACE, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([pfMZRyidxOtNSL_query]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : true, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([GBwsvQXrQgvnVe_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FklAjYNdlRYXaZx_1(id));
        features.FuuTfdCMpLI9RVD_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFuuTfdCMpLI9RVD_1 = { "UdzMzeqDu0Ps.first" : [-0.0020980150746119797, -0.0016338687042733563, -0.5000000000000004, -0.8660254037844385, -0.0024639793416550817, 0.0015360206583449184], "UdzMzeqDu0Ps.second" : [-0.0022474173818980768, -0.0033212551230967086, 0.8660254037844384, -0.5000000000000006, -7.143070159179076E-4, 0.0012856929840820927], "UdzMzeqDu0Ps.third" : [2.894054002530082E-5, -0.0019498735142776979, 0.5000000000000003, 0.8660254037844385, -0.0023258302724817248, 0.0016741697275182755], "UdzMzeqDu0Ps.fourth" : [-3.160031883826647E-4, 1.824445258775117E-4, -0.8660254037844385, 0.5000000000000004, -0.0013648890517550232, 6.351109482449764E-4] };
                    {
                    }
                    var HKOkdBVyhzjadR_query;
                    HKOkdBVyhzjadR_query=qCompressed(1.0,"&34a$eJx9kVt3ojAUhf9M5rEuwlUeuQShKmrCrNa+sAJEoQqhECn8+wGdmc5l6VuS85199j75Zmtgd2HNsNZIAjLWFB3LvIaXluxIa51AGWRFS8ukOF6oKHjlUkEtuJb/r0RDzQhUwAYHiyC0VrGLtih0UejsiQl4UxyLip5bSx2FNUIBq0QhhqnLpgD9vhAVIHeBRjd50Qre3B7nwMHIioJNOBZ4zZrryCCzZRBkFiQQznTgfXYf2cHqh64jxbMdS59Fwzb1OP1jingVygBZosjxYxRGQbQnDLQnJtL8ZiDISDoK7TzeDXqynH8PccKF4OXkGWtYxwaeYxMnOMUZZuQJKjMFCF4/qKvgzA7iAaCBcTe5wJpjjOE9y0ETRAxQtETQRkTYdNJbRhN4vYnMplLLBc+7cBVLvEa9aC4Zw+m0JWsbTwrT52E4fRSWsYJVS//bwC/BJwa8t53E9a7XtvKlnS9j+NNaCk7N9mDs/e7Fk/x//Mtf1PE1WrgJ9o02p/epZ+kloEfjtSv9/j7VbkSSJsJWVu4Diryn69JaLa1OSe9TQVWefHWX9/3beSQgvSIw8f5IDw/A2yb1dlPxofWU6l29xofsq+EGP8l0ZozrTzg/M1rx2r4dxqVrYI3wAv0Aas0ILA==",id);
                    annotation { "Feature Name" : "Sketch 8" }
                    var sketch = newSketch(context, id + "FuuTfdCMpLI9RVD_1", { "sketchPlane" : qUnion([HKOkdBVyhzjadR_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skLineSegment(sketch, "UdzMzeqDu0Ps.first", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "UdzMzeqDu0Ps.second", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "UdzMzeqDu0Ps.third", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "UdzMzeqDu0Ps.fourth", { "construction" : false, "index" : "4" });
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "UdzMzeqDu0Ps.first", "localSecond" : "UdzMzeqDu0Ps.second" });
                    }
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "UdzMzeqDu0Ps.first", "localSecond" : "UdzMzeqDu0Ps.third" });
                    }
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "UdzMzeqDu0Ps.second", "localSecond" : "UdzMzeqDu0Ps.fourth" });
                    }
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "UdzMzeqDu0Ps.first.end", "localSecond" : "UdzMzeqDu0Ps.second.start" });
                    }
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "UdzMzeqDu0Ps.second.end", "localSecond" : "UdzMzeqDu0Ps.third.start" });
                    }
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "UdzMzeqDu0Ps.third.end", "localSecond" : "UdzMzeqDu0Ps.fourth.start" });
                    }
                    {
                        skConstraint(sketch, "UdzMzeqDu0Ps.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "UdzMzeqDu0Ps.fourth.end", "localSecond" : "UdzMzeqDu0Ps.first.start" });
                    }
                    {
                        var TEitnpPRoKBJHC_query;
                        TEitnpPRoKBJHC_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$p4LrqJwpwdSUcenter",id);
                        skConstraint(sketch, "ZTUpNx23bsYM", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "externalEntity1" : qUnion([TEitnpPRoKBJHC_query]), "localEntity2" : "UdzMzeqDu0Ps.fourth" });
                    }
                    {
                        skConstraint(sketch, "LwWlSNDMMOjn", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "UdzMzeqDu0Ps.third", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.48833277092279737, "labelDistance" : 0.0011556168281342271 * meter });
                    }
                    {
                        skConstraint(sketch, "6PgTF6z7jJDb", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "UdzMzeqDu0Ps.fourth", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -0.8602393082117694, "labelDistance" : 0.00222559466878349 * meter });
                    }
                    {
                        var zMMluXImDgeoXX_query;
                        zMMluXImDgeoXX_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$jg1H148Ce1EL",id);
                        skConstraint(sketch, "SSVmqeyPCg44", { "constraintType" : ConstraintType.ANGLE, "index" : "1", "name" : "", "externalFirst" : qUnion([zMMluXImDgeoXX_query]), "localSecond" : "UdzMzeqDu0Ps.first", "angle" : { 'value' : try(60 * degree), 'expression' : "60 deg" }.value, "clockwise" : false, "aligned" : false, "flipped" : true, "labelAngle" : 0.4379028799361096 * radian, "labelDistance" : 0.0018518258004888198 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFuuTfdCMpLI9RVD_1);
                    skSolve(sketch);
                }
            };
        try(features.FuuTfdCMpLI9RVD_1(id));
        features.FMsUP5YMtJUc5sK_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var FewfIYdUMEFWFw_query;
                    FewfIYdUMEFWFw_query = qSketchRegion(id + "FuuTfdCMpLI9RVD_1", true);
                    var zFFJWtlJbjTDTi_query;
                    zFFJWtlJbjTDTi_query=qCompressed(1.0,"&24a$eJx9UE2TmjAY/jNvj+sYBJQjQqRpC2jC7qwnJpCsZlSCIVbdX1+QmV523FuS5zPPj6UHm4s099RjFQhp1F8pVkafomnqM+SAUB0/VWp34VbpJuaWhyh1viLFvZUMzSCnJCFZ+KeM8RpnMc6iLQtAG7VTDT92od8be4yDbKyy90G15ID/X5gLOE5w32WvOqvN+LiAiOKwIHnWA7qV5hFJxNIBIkLEEJr4sMpM3EwNf33VbnY6l+iqjMzbPv08fPBhJID9xkX0s8RZQYotk9AdpK33YwEiWD1BUImdMC4nqZ/E06Eu9ahP53RBA1rRmgoq2Qua9Uz0Leo8QWvwTIqIdH6xTpOnJPZ+3Lh775AUxjwlyeRq3o+fdhP4W+pF836/VRjhgcfmoDpmubEFDaJ6nCmAVX7zZ6xa0AN/u9bXEukW36y5CEnrYehwXT4cPIrkGPfQvqCPybyXV1ofJW90uxwPvciFKF9v/wHMFrrO",id);
                    var UbanEzFkOHSGuW_query;
                    UbanEzFkOHSGuW_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "center-opening" }
                    extrude(context, id + "FMsUP5YMtJUc5sK_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([FewfIYdUMEFWFw_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([zFFJWtlJbjTDTi_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([UbanEzFkOHSGuW_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FMsUP5YMtJUc5sK_1(id));
        features.FNM8a6CqaeyIl6M_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SVOjDyvSzdrZkz_query;
                    SVOjDyvSzdrZkz_query=qCompressed(1.0,"&252$eJxlkEFzmzAQhf/M9miPRcAORyyESxIwlcAOvTAyUhLVjkVAtLF/fQXMdJrkII2k1Xvv2/229uBHL9tLsmQHELJVv6WIWv0aOHiReHQx7Aw5IFTHXw/quedG6XPIDQ9Q4nyt5JdGMnQDWxpv4jR4qEKSkTQkKS6ZD7pVz+rMT12ARmMO8myUuQyqNQfy78JcIOGGWKYX1RndTo+3gCkJ8nib2oJuZDtGxmLtQCwCxBCaLyHSmYu06+/vCpPgbYX+qFZuG5v+NjQ6Gglg9yTH3yuS5nFeMgndUZr6ZQKIBathd9VHvPEei/0uoh5eWaIowISu6C31cT2l+RAdT8GvMhUnWj7yn+8V0g15N20vJK1te2xPsrwahR5F7n/qGfLmK2tw0Pok+Vk36+lgZS7gbVaO80fDlKlDb6g7jczaLD8yzCREfZ8/CZw0D7FPd2GFaE0Flayee1CIa3KVb2G/yLon1XbmM8hggezYkq7IvDIxd0XtdfejB1p9ips5jv3s28XBgvoQpzmhjODcQndKyBD9Bc8Xukg=",id);
                    var BaRScctPSFjcJM_query;
                    BaRScctPSFjcJM_query=qCompressed(1.0,"&252$eJxlkEFzmzAQhf/M9miPRcAORyyESxIwlcAOvTAyUmPVjkVANLF/fQXMdNr0II2k1Xvv2/2y9uBbL9trsmQHELJVv6SIWv0aOHiReHQx7Aw5IFTHXw/qpedG6UvIDQ9Q4vxfya+NZOgOtjTexGnwVIUkI2lIUlwyH3SrXtSFn7sAjcYc5MUocx1Uaw7kz4W5QMINsUxH1RndTo/3gCkJ8nib2oJuZDtGxmLtQCwCxBCaLyHSmYu06+8fCpPgbYXeVSu3jU1/GxodjQSwR5LjrxVJ8zgvmYTuJE19nABiwWrY3fQJb7znYr+LqIdXligKMKErek99XE9pPkSnc/CzTMWZls/8+0eFdEM+TNsLSWvbHtuTLK9GoUeR+5d6hrz5yhoctD5LftHNejpYmQt4m5Xj/NEwZerQO+pOI7M2y38ZZhKivs9/CJw0T7FPd2GFaE0Flayee1CIW3KTb2G/yDpzVK34DDJYIDu2pCsyr0zMQ1F73ePogVaf4maOYz/7dnGwoD7EaU4oIzi30J0SMkS/AcpZujs=",id);
                    var zRWlGtEAwrCNDC_query;
                    zRWlGtEAwrCNDC_query=qCompressed(1.0,"&24c$eJxlUVuTmyAU/jOnj8kEozE+GsWU7nop6Hby5KDQxNmNGNRms7++qDOddvsAw+Hw3Q5fDg58H6V+xA6rQEjd/JIi0urqW8Emduhm2hmyQDQ9v1bNeeRDo9qQD9xHsfV/J390kqEtpJQcSeI/lyHOcBLiJDgxD5Ruzk3L33ofzcQcZDs0w2NCHTjgPwWzAYdHbDxdmn5QerncQ0Cxn5M0MQ3VST1LEnGwgAgfMYTWO4gSHbYbzYtC2cn1VqJ7o2XaGfXbFHQmEsCecB58LXGSk/zEJPSvcqgviwEiWL1GUImz0DYn8e4YWtQJXGMq8gNMXbqnXlAvgh5E6ftuy6o9feUv9/peItXh90GPQtLaJGQ/cJaXM9ChyP4LvULu2jUElVJvkreqOywHA7MhSLPT/AVoGjS16Jbay9QMze5fDysJ0TjmP0UQd8/Eoy9hiWhNBZUmiAOF+Ig/5C0cN1k/XBotPhuZKNAeorgvMucUD9+K2umfZg7kfpJbWbZ5XJlVgzHqAUlyTBkO8t+Whbh1",id);
                    var vvVuOhKiFeucdx_query;
                    vvVuOhKiFeucdx_query=qCompressed(1.0,"&258$eJxlkEFzmzAQhf+MerTHwmDDESTh0hjsSpCOT4xAiqOJjbCANs6vj4C0B/em1e5779v9Fnng5yDNPd2wCghp1G8pYqOvoYNWqcegA4Tq+LVS54H3SjeY9zyEqfN/J7+3ksE1ONBkl2ThvsTkSDJMMnRiAdBGnVXDL92XMQey6VV/H1URB+RfwVxA8I5YmlfV9drMnz5AlIR5cshsQ7fSTJGJiByQiBAyCJcbEGcGNyvDi0K72fVWwj/KyENr02/jipORAOyJ5Oh7SbI8yU9Mgu5N9vXrDJAIVi8hqMRZGJcn6WaH4YhLPbqhW+rTgFa0poJKtoBrO+lQD20tchwiMg+gesbxQewOK794i/32HT+jpxLqNlaXi+xpbdeP9vY45aibAuB4VOrQNXXDh8i/jgsJ4mHIXwRK230S0Gdcwi+YeumBQnykH/KGh9Wxe1Gm660DfLAIQJx2xdE7pf2Pova6CYq892YQcqJiv8gxn6ge8heOs9xafaX1RfJGt9H8sKoAJFlOKCMot5folJDY+QTjrL26",id);
                    annotation { "Feature Name" : "Fillet 7" }
                    fillet(context, id + "FNM8a6CqaeyIl6M_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([SVOjDyvSzdrZkz_query, BaRScctPSFjcJM_query, zRWlGtEAwrCNDC_query, vvVuOhKiFeucdx_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FNM8a6CqaeyIl6M_1(id));
        features.FYIYMHGxmYQiwfR_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var HkAlXVAbNmdsxv_query;
                    HkAlXVAbNmdsxv_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FoP41o49WJUtMCO_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$VzokCG5XUWVFR5R6R7R8S7$isStartFR9CcA1S11.9$FklAjYNdlRYXaZx_1opExtrudeRcS8$CAP_EDGER5R6R7R8R9CcA1S-15.7.9$booleanopBooleanRcS4$COPY",id);
                    annotation { "Feature Name" : "Chamfer 1" }
                    chamfer(context, id + "FYIYMHGxmYQiwfR_1", { "entities" : qUnion([HkAlXVAbNmdsxv_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FYIYMHGxmYQiwfR_1(id));
        features.F6PdBjCF74jboDA_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var QNOfNrSaBFuqTr_query;
                    QNOfNrSaBFuqTr_query=qCompressed(1.0,"&2a3$eJx9UU1z2jAU/DPqEQYZC+KjkWXqJDauZCDuxSMsEVQIcmS5Dfz6ytBmyGQmB2n0sbtv971vMwR+dNKcUsQ2QEijfksRG/0SeniUIjrqdwY9IFTLXzbqueNW6WPELQ9h6n3+KU6NZHAMFjSZJ1n4WEUkJ1lEMlyyAGijntWRH9oQXoQ5kEer7KlnzTgg7xfmAxLNifO0U63V5vp4BzAlYZEsMvehG2kuJRMx80AiQsggHE5ArHMfaj9Y3y9tihcV/KOMXDSu+msf9CIkAHsgBf5ekaxIipJJ0O6lrXdXA4lgNVid9R7P0dNyvYopwlPnKA4xoVN6RwNcX6sFIN4fwl9lJg60fOI/3yqoG/JmTSckrV08tiZ5UV2IiEL/hj2AaDh1AhutD5IfdTO7HhzNB3iRl65BEwr7LlOPjqkfji8TQXTy0cNAgrjriq3AafOYBHQVVZDWVFDJ6iECS3FOz/I16kZ5u1WmtR9VKJT/wAO4dXC7U0Z8BZmAre6M3b3nYVOgWma5sfGNKegGkbbLHJWpvV/WqH3oXfUTDPP//bgNMvCmjhS4xYHDBSDJCkIZwcVflW7S5w==",id);
                    annotation { "Feature Name" : "Chamfer 3" }
                    chamfer(context, id + "F6PdBjCF74jboDA_1", { "entities" : qUnion([QNOfNrSaBFuqTr_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.F6PdBjCF74jboDA_1(id));
        features.FjRrksvgq9X3CeN_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vgwMfmOFwkdEqA_query;
                    vgwMfmOFwkdEqA_query=qCompressed(1.0,"&2c0$eJx9UltzojAU/jNnH3UIF5XHGEJlW9EmTLs+MQHSkgqGYqzrv2/A7U47nekDGZJzvttJfi0DuD/J/rIOeAGV7NWbrOJet9glzjpgjl1nHLlQqaNoC/V8EkbpQySMwGjtfq9kl05y5MGGJTdJiu/yiG5pGtGU7HgIulfP6iCaI/YHei5AHowylwG1FED/b7gPNLqh1lOtjkb318MFEEZxlmxSW9Cd7EfJpFq6kFQYcYSmM4hDZ3ZhMxLu2rperHJ0Vr3cdFb9dQg6ElXAb2lGVjlNsyTbcQnHvTRlfTWQVLy0RFHTLhdlbzgRdaGN0e04koDN2JwtWMgKVrKKST5B3tQDo7sf6j408sn80BCAnU1tWEDmNnyMCR2a+BzUkRvRm4yFpLxmDCF2H9LgrJz0HDw8rtIc6Y7+Nf2pkqwcpoS3+cgQMCSuWiN2guR0buGF1o0UB90trz8W5APZbHejPzTcLHOZx3yMvjr+cDCREJcv7X6x7/Z/zH301uToX5YSYo1fUSKcVUO/ORiw6AliP9T05NUvGPO737cD2L4F/ki32Yfxz4oTN5xOXNd+HtjOEJI0o4xTkr0DRBHaLw==",id);
                    var OqvipFewiNXzHL_query;
                    OqvipFewiNXzHL_query=qCompressed(1.0,"&2c0$eJx9UltzojAU/jNnH3UMF5XHGIKyrWgTpq1PTIS0pIJhY6zrv9+A253tdKYPZEjO+W4n+bEI4eEszXUd8j1U0qh3WSVGt9gjk3XIJm6dcuRBpU6i3avXs7BKH2NhBUZr72slv3aSIx82LF2mGb4vYrqlWUwzsuMRaKNe1VE0Jxz09FyAPFplrz1qIYD+2/AAaLykzlOtTlab2+EcCKM4TzeZK+hOmkEyrRYepBVGHKHxFJJoMr2yKYl2bV3PVwW6KCM3nVP/1QcdiCrgdzQnq4JmeZrvuITTQdqyvhlIK146orhpF/PSWE5EvdfW6nYYScimbMbmLGJ7VrKKST5C/tgHq7tv6gE08sV+0xCCm01tWUhmLnyCCe2b+AzUiVthbM4iUt4yRpB4j1l4UZPsEj4+rbIC6Y7+tuZcSVb2U8LbYmAIGRI3rQE7QnI8c/C91o0UR90tbj8OFADZbHeDP9TfLPOYzwKMPjv+cDCSkJRv7WF+6A7P9iF+bwr0N0sJviEenSybiwq+OOix6AWSINL07NdvGPP7n3c92L0F/kS3+Yfx/xVHXjQeeZ77fHCdEaRZThmnJP8DOl3aGg==",id);
                    annotation { "Feature Name" : "Chamfer 5" }
                    chamfer(context, id + "FjRrksvgq9X3CeN_1", { "entities" : qUnion([vgwMfmOFwkdEqA_query, OqvipFewiNXzHL_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FjRrksvgq9X3CeN_1(id));
        features.F1KQuZq6jyiYoZ4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF1KQuZq6jyiYoZ4_1 = { "bOYeUOIUXyHU.bottom" : [0.003051413422093108, 0.00608, 1.0, 0.0, -5.11413422093107E-4, 0.0037885865779068925], "bOYeUOIUXyHU.top" : [0.003620248862467021, 0.004080000000000001, 1.0, 0.0, -0.0010802488624670195, 0.0032197511375329797], "bOYeUOIUXyHU.left" : [0.002540000000000001, 0.004220809483449467, 5.551115123125783E-17, -1.0, -0.0018591905165505334, 1.408094834494649E-4], "bOYeUOIUXyHU.right" : [0.006840000000000001, 0.004220809483449465, -1.6081226496766366E-16, -1.0, -0.0018591905165505351, 1.4080948344946404E-4], "P7h9aD9ABjPP.bottom" : [-0.0047629893286526195, 0.00154, 1.0, 0.0, -0.0033470106713473797, 9.529893286526207E-4], "P7h9aD9ABjPP.top" : [-0.008089461217820643, 0.00354, 1.0, 0.0, -2.0538782179356507E-5, 0.0042794612178206435], "P7h9aD9ABjPP.left" : [-0.00811, 0.0025399999999999997, -1.8369701987210297E-16, 1.0, -0.0010000000000000005, 0.0010000000000000005], "P7h9aD9ABjPP.right" : [-0.003809999999999999, 0.00254, -1.8369701987210297E-16, 1.0, -0.001, 0.001], "BhDdLbEpU7x9" : [-0.0038099999999999996, 0.00254], "e2NXwzqM9Bxw" : [3.141592653589793], "TCWIbSgZI5ig" : [2.551063935260011E-16] };
                    {
                    }
                    var XPiBfzeVfqbTRZ_query;
                    XPiBfzeVfqbTRZ_query=qCompressed(1.0,"&212$eJx1kMtugzAQRX/G3VaQ8OrSARPcJEBspDw2yAYKzgMoNpT8fUMidVNlOXPPzJ25bwsTbPuiu20sqs9ALiS7clH2TImm9phiUN/M/ivJrS2oPgcRwUscwnXqoRiFHgrdA/0ATSdKUbOLhJarbUzKQFEroW7T1IIB9FdQAyBviSgHlZCq6Z5NB7gEwQRH4V1o2qJ7WOJ8MQM4hzrV9XcL+Met1ljDaMazXjqrVP8RXRG1d/fv6Z3HohzQFUrcIEVhgpMDLYA8FyqrngfgnGbg3MVf9iEYdr4WTLcSg5jEIjZxCCOcZGSCyn2y9DgJbFmxl9CntsOstPfDNRhfQjJSPONqMV97ryF6yjZXuF7BYZ69hHB9PQfGthrH44UYrnWP0ocumjhqAyGpYp1KiOPyZ2IfwI95G0d1c5P+vD4Zqd60aFRdnxeET5nDOJ02/ALgjqtx",id);
                    annotation { "Feature Name" : "Sketch 9" }
                    var sketch = newSketch(context, id + "F1KQuZq6jyiYoZ4_1", { "sketchPlane" : qUnion([XPiBfzeVfqbTRZ_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skLineSegment(sketch, "bOYeUOIUXyHU.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "bOYeUOIUXyHU.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "bOYeUOIUXyHU.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "bOYeUOIUXyHU.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "P7h9aD9ABjPP.bottom", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "P7h9aD9ABjPP.top", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "P7h9aD9ABjPP.left", { "construction" : false, "index" : "8" });
                    skLineSegment(sketch, "P7h9aD9ABjPP.right", { "construction" : false, "index" : "9" });
                    skPoint(sketch, "BhDdLbEpU7x9", { "construction" : false, "index" : "1" });
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "bOYeUOIUXyHU.top", "localSecond" : "bOYeUOIUXyHU.left" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "bOYeUOIUXyHU.bottom", "localSecond" : "bOYeUOIUXyHU.top" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "bOYeUOIUXyHU.left", "localSecond" : "bOYeUOIUXyHU.right" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "bOYeUOIUXyHU.top" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "bOYeUOIUXyHU.bottom.start", "localSecond" : "bOYeUOIUXyHU.left.start" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "bOYeUOIUXyHU.bottom.end", "localSecond" : "bOYeUOIUXyHU.right.start" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "bOYeUOIUXyHU.top.start", "localSecond" : "bOYeUOIUXyHU.left.end" });
                    }
                    {
                        skConstraint(sketch, "bOYeUOIUXyHU.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "bOYeUOIUXyHU.top.end", "localSecond" : "bOYeUOIUXyHU.right.end" });
                    }
                    {
                        skConstraint(sketch, "E1yot8l8mjeP", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "bOYeUOIUXyHU.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5799364369685798, "labelDistance" : -0.0017177479340842773 * meter });
                    }
                    {
                        var HCtzbaHrTCiqKs_query;
                        HCtzbaHrTCiqKs_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$3toV5mC8pmYh",id);
                        skConstraint(sketch, "e2NXwzqM9Bxw", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([HCtzbaHrTCiqKs_query]), "localSecond" : "bOYeUOIUXyHU.right", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -0.12538122603945234, "labelDistance" : -0.0015679108592867863 * meter });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "P7h9aD9ABjPP.top", "localSecond" : "P7h9aD9ABjPP.left" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "3", "name" : "", "localFirst" : "P7h9aD9ABjPP.bottom", "localSecond" : "P7h9aD9ABjPP.top" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "4", "name" : "", "localFirst" : "P7h9aD9ABjPP.left", "localSecond" : "P7h9aD9ABjPP.right" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "3", "name" : "", "localFirst" : "P7h9aD9ABjPP.top" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "P7h9aD9ABjPP.bottom.start", "localSecond" : "P7h9aD9ABjPP.left.start" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "P7h9aD9ABjPP.bottom.end", "localSecond" : "P7h9aD9ABjPP.right.start" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "P7h9aD9ABjPP.top.start", "localSecond" : "P7h9aD9ABjPP.left.end" });
                    }
                    {
                        skConstraint(sketch, "P7h9aD9ABjPP.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "P7h9aD9ABjPP.top.end", "localSecond" : "P7h9aD9ABjPP.right.end" });
                    }
                    {
                        skConstraint(sketch, "BhDdLbEpU7x9.positionSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localEntity1" : "BhDdLbEpU7x9", "localEntity2" : "P7h9aD9ABjPP.right" });
                    }
                    {
                        var kaCxNgovRgfQgh_query;
                        kaCxNgovRgfQgh_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9yBnESDv2zbNcenter",id);
                        skConstraint(sketch, "WyVwQpPg4JdM", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "externalFirst" : qUnion([kaCxNgovRgfQgh_query]), "localSecond" : "BhDdLbEpU7x9" });
                    }
                    {
                        var StSeEaXpIYAIOl_query;
                        StSeEaXpIYAIOl_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$9yBnESDv2zbN",id);
                        skConstraint(sketch, "TCWIbSgZI5ig", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "externalFirst" : qUnion([StSeEaXpIYAIOl_query]), "localSecond" : "P7h9aD9ABjPP.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "halfSpace0" : DimensionHalfSpace.LEFT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.6482598379849135, "labelDistance" : 0.00515694029904902 * meter });
                    }
                    {
                        skConstraint(sketch, "i1wHtGY4BtWk", { "constraintType" : ConstraintType.LENGTH, "index" : "3", "name" : "", "localFirst" : "P7h9aD9ABjPP.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.15659591552504093, "labelDistance" : -0.002892281680703164 * meter });
                    }
                    {
                        var ZDQiWWcTTkwswp_query;
                        ZDQiWWcTTkwswp_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$3toV5mC8pmYhcenter",id);
                        skConstraint(sketch, "r3IASY4lnBRn", { "constraintType" : ConstraintType.MIDPOINT, "index" : "3", "name" : "", "externalEntity1" : qUnion([ZDQiWWcTTkwswp_query]), "localEntity2" : "bOYeUOIUXyHU.left" });
                    }
                    skSetInitialGuess(sketch, initialGuessF1KQuZq6jyiYoZ4_1);
                    skSolve(sketch);
                }
            };
        try(features.F1KQuZq6jyiYoZ4_1(id));
        features.FSgwJBoiBwMNxp0_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var VgQphtcitCdwYA_query;
                    VgQphtcitCdwYA_query = qSketchRegion(id + "F1KQuZq6jyiYoZ4_1", true);
                    var rhWznUFFjcSKyz_query;
                    rhWznUFFjcSKyz_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 8 hotswap metal cutout" }
                    extrude(context, id + "FSgwJBoiBwMNxp0_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([VgQphtcitCdwYA_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(0.1 * millimeter), 'expression' : "0.1 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([rhWznUFFjcSKyz_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FSgwJBoiBwMNxp0_1(id));
        features.FKNNSExECPEFV2N_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var ZiULWhNLKbmHgi_query;
                    ZiULWhNLKbmHgi_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F1KQuZq6jyiYoZ4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$bOYeUOIUXyHUtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FSgwJBoiBwMNxp0_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var OcdeDWknhczPOe_query;
                    OcdeDWknhczPOe_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F1KQuZq6jyiYoZ4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$bOYeUOIUXyHUbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FSgwJBoiBwMNxp0_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var ANGZFkmEwTZZMK_query;
                    ANGZFkmEwTZZMK_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F1KQuZq6jyiYoZ4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$P7h9aD9ABjPPbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FSgwJBoiBwMNxp0_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var ArvMXtJNGlZRFs_query;
                    ArvMXtJNGlZRFs_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F1KQuZq6jyiYoZ4_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$P7h9aD9ABjPPtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FSgwJBoiBwMNxp0_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var VERRVpBDICIAVJ_query;
                    VERRVpBDICIAVJ_query=qCompressed(1.0,"&225$eJxlUF1vqjAY/jPvuZxZEUUuC5Qd5kRsSXbcDam00fpBGRQd+/UrkizZzt37kefzTzCDTSebfjVnOxCyUVcp4kZfsBM+rmYMOSBUyy87te+4UbqKuOEYrZz/P3lfS4amsKbJU5LilyIiGUkjkoZb5oNu1F5V/NxidCfmICujTD+gAg7ke2EukOiJWDcH1RrdjMcFhJTgPFmn9qFr2dwlExE4kAiMGEKTOcTl8XJanOrTP7OJrucC3VQj17VVfx8i3okEsCXJw78FSfMk3zIJ7Uma8jAaSAQrwe+DirDo6nzuUjoLPesoxiGhHl1QPyxHNR9i19ekmx6OGLOX52WBdE0+TNMJSUsbj72SLC8G4JCXoqE06tApdccG6IzOf1I+SIjRctO9vc+PvdrqN7dAtKSCSlZOppB5B59HPg6OWWZ0bfHI/UWAbAdsf3sOtApuq/SjfrwzIO+X2AOSE89G2Gl9lrzSdTAO1rgPSZoTykiY29ytEjJyvgAn6q66",id);
                    var TSPsLifOrzRwgf_query;
                    TSPsLifOrzRwgf_query=qCompressed(1.0,"&228$eJxlkN1uozAQhV9m9rJVTUgIlwZMl6YhxEbapjfIYCtxfjAFk5Q+/ZogrbTtncejOed851cwh20v22G9YCUI2aqrFHGrL9gJn9ZzhhwQquOXUu17bpSuI244Rmvn5yYfGsnQDDY0eU5S/FpEJCNpRNJwx3zQrdqrmp87jO7CHGRtlBnGq4AD+TcwF0j0TGyag+qMbqfPJYSU4DzZpHahG9neLRMROJAIjBhCjwuIq+PltDw1pzezja7nAt1UKzeNdf8YEe9CAtiK5OHvgqR5ku+YhO4kTXWYAiSCVeAPQU1YdHW+ypTOQ88minFIqEeX1A+ryc2H2PU16WeHI8bs9WVVIN2QT9P2QtLK4rE/JMuL8XDkpWgsjTp0Rt2pATqni/8lHyTEaLXt3z8Wx0Ht9LtbIFpRQSWrLF3mHXwe+Tg4ZlmpjdEXK4HcbxrI1sD2t5dAq+C2Tj+bp7sI8r75PSD56FmKUuuz5LVugulhs/uQpDmhjIS5Re+UkJHzF16jr/8=",id);
                    var rcrOICaEpyENXP_query;
                    rcrOICaEpyENXP_query=qCompressed(1.0,"&225$eJxlUNtyojAYfpnsZZ2Gg8plCKFNrVAT7JbeMEgyGhVDIdTy9g0yszPb3v2H+Y5/Qh9setkO6znfASFb9SlF3OoaOfh+7XPoAKG6st6pfV8apS9RaUoE187vTzY0kkMXpIw+0AQ9FxF5IUlEEpzzAOhW7dWlPHcI3ohLIC9GmWFEhSUg/xbuARI9EOvmoDqj2+m4BJgRlNE0sQ/dyPYmSUXoACoQ5BDO5iCujvVpeWpOb2YTfZ4LeFWtTBur/jFGvBEJwFckw48FSTKa5VyC7iRNdZgMUMEr4Br96td42dT5gfl4YR3FCBO2YEsW4GpSC0DsBZr07uGIEH9+WhVQN+TLtL2QrLLx+F/ykhUjcMzL4Fgac5jLvKkB5rP5/5R3EsRwtenfP+bHQeX63Ssgq5hgklczF+zSXG5Tun0bHrdGNxYPvR8E0HbA99enUKvwuk6+mvsbA1z8ELuDcrawEXZan2V50U04DdZ4AGiSEcYJzmzuTgkZwW9/w69c",id);
                    var KchpNpPzZoMKMU_query;
                    KchpNpPzZoMKMU_query=qCompressed(1.0,"&228$eJxlkFFzojAUhf9M9rGdBkHlMYTQplaoCe6WvjBAMhoVQyFU+fcNMtOZdt9yc+eec77zJ/DAppftsJ7zEgjZqk8polbXyMEPa49DBwjVFXWpdn1hlD6HhSkQXDv/b9KhkRzOQMLoI43RSx6SVxKHJMYZ94Fu1U6di1OH4E24APJslBnGq6AA5HvgLiDhI7Fp9qozup0+lwAzglKaxHahG9neLKkIHEAFghzC+zmIqkN9XB6b45vZhJ+nHF5UK5PGun+MiDchAfiKpPgpJ3FK04xL0B2lqfZTACp4BWZG//VqvGzqbM88vLCJIoQJW7Al83E1ufkgcn1N+tn+gBB/eV7lUDfkatpeSFZZPP6PvKb5eDjyMjiWxhw2Y+7UAPPY/KfknQQRXG3694/5YVCZfndzyCommOSVpSuTTG4Tun0bnralNkbXVgK6vzSgrYHvLs+BVsFlHV+bh5sIXPzyu4PyfmEpSq1PsjjrJpgeNrsPaJwSxglOLXqnhAzhF7hlsKE=",id);
                    annotation { "Feature Name" : "Fillet 10" }
                    fillet(context, id + "FKNNSExECPEFV2N_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([ZiULWhNLKbmHgi_query, OcdeDWknhczPOe_query, ANGZFkmEwTZZMK_query, ArvMXtJNGlZRFs_query, VERRVpBDICIAVJ_query, TSPsLifOrzRwgf_query, rcrOICaEpyENXP_query, KchpNpPzZoMKMU_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES, "nonCircularRadius" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value });
                }
            };
        try(features.FKNNSExECPEFV2N_1(id));
        features.FHnpzwcKnx09wyi_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFHnpzwcKnx09wyi_1 = { "UumIX10ucauV.bottom" : [1.3939762720838184E-4, 0.0035, 1.0, 0.0, -0.0046393976272083816, 0.004360602372791618], "UumIX10ucauV.top" : [1.3010426069826046E-18, 0.005500000000000001, 1.0, 0.0, -0.0045000000000000005, 0.004499999999999999], "UumIX10ucauV.left" : [-0.004500000000000001, 0.004519759211689234, -1.8369701987210297E-16, 1.0, -0.0010197592116892337, 9.802407883107676E-4], "UumIX10ucauV.right" : [0.0045, 0.004519759211689234, -1.8369701987210297E-16, 1.0, -0.0010197592116892337, 9.802407883107676E-4], "yMtLVdZRmo4L" : [0.0, 0.0011812279544189813, 0.0, 1.0, -0.0011812279544189813, 0.0023187720455810188] };
                    {
                    }
                    var dFPGbPtUPxZzJl_query;
                    dFPGbPtUPxZzJl_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FXcFNZGRJmSXdTc_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 13" }
                    var sketch = newSketch(context, id + "FHnpzwcKnx09wyi_1", { "sketchPlane" : qUnion([dFPGbPtUPxZzJl_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skLineSegment(sketch, "UumIX10ucauV.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "UumIX10ucauV.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "UumIX10ucauV.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "UumIX10ucauV.right", { "construction" : false, "index" : "4" });
                    skLineSegment(sketch, "yMtLVdZRmo4L", { "construction" : true, "index" : "5" });
                    {
                        skConstraint(sketch, "UumIX10ucauV.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "UumIX10ucauV.top", "localSecond" : "UumIX10ucauV.left" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "UumIX10ucauV.bottom", "localSecond" : "UumIX10ucauV.top" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "UumIX10ucauV.left", "localSecond" : "UumIX10ucauV.right" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "UumIX10ucauV.top" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "UumIX10ucauV.bottom.start", "localSecond" : "UumIX10ucauV.left.start" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "UumIX10ucauV.bottom.end", "localSecond" : "UumIX10ucauV.right.start" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "UumIX10ucauV.top.start", "localSecond" : "UumIX10ucauV.left.end" });
                    }
                    {
                        skConstraint(sketch, "UumIX10ucauV.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "UumIX10ucauV.top.end", "localSecond" : "UumIX10ucauV.right.end" });
                    }
                    {
                        skConstraint(sketch, "7B6XF9L6NFBi", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "UumIX10ucauV.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(9 * millimeter), 'expression' : "9 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.3146067395385147, "labelDistance" : 7.061308715492487E-4 * meter });
                    }
                    {
                        skConstraint(sketch, "nQnHBGUKFErb", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "UumIX10ucauV.left", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5673895444075819, "labelDistance" : -0.0014932819330133493 * meter });
                    }
                    {
                        var JZnvxhbysDxlAx_query;
                        JZnvxhbysDxlAx_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$jg1H148Ce1EL",id);
                        skConstraint(sketch, "yMtLVdZRmo4L.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "yMtLVdZRmo4L.start", "externalEntity2" : qUnion([JZnvxhbysDxlAx_query]) });
                    }
                    {
                        skConstraint(sketch, "yMtLVdZRmo4L.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localEntity1" : "yMtLVdZRmo4L.end", "localEntity2" : "UumIX10ucauV.bottom" });
                    }
                    {
                        skConstraint(sketch, "e3jPCNuiniLj", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "yMtLVdZRmo4L" });
                    }
                    {
                        skConstraint(sketch, "QuifONca1tzP", { "constraintType" : ConstraintType.LENGTH, "index" : "3", "name" : "", "localFirst" : "yMtLVdZRmo4L", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.39158582674041503, "labelDistance" : 0.0034605981782078743 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFHnpzwcKnx09wyi_1);
                    skSolve(sketch);
                }
            };
        try(features.FHnpzwcKnx09wyi_1(id));
        features.FUNsazUJT3ChgmT_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var GkLNIMpVPVjDcA_query;
                    GkLNIMpVPVjDcA_query = qSketchRegion(id + "FHnpzwcKnx09wyi_1", true);
                    var FCSeCBmbdpuSZN_query;
                    FCSeCBmbdpuSZN_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 10" }
                    extrude(context, id + "FUNsazUJT3ChgmT_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([GkLNIMpVPVjDcA_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(2.5 * millimeter), 'expression' : "2.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([FCSeCBmbdpuSZN_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FUNsazUJT3ChgmT_1(id));
        features.FZnlPl8hnyOdgnM_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var erQePAKZeZVKcF_query;
                    erQePAKZeZVKcF_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHnpzwcKnx09wyi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$UumIX10ucauVtopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FUNsazUJT3ChgmT_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var ShPallyqBFgbit_query;
                    ShPallyqBFgbit_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHnpzwcKnx09wyi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$UumIX10ucauVbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FUNsazUJT3ChgmT_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var yGHAaqpWxoWhql_query;
                    yGHAaqpWxoWhql_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHnpzwcKnx09wyi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$UumIX10ucauVtopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FUNsazUJT3ChgmT_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var UPlbIRroQbzKci_query;
                    UPlbIRroQbzKci_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHnpzwcKnx09wyi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$UumIX10ucauVbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FUNsazUJT3ChgmT_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 11" }
                    fillet(context, id + "FZnlPl8hnyOdgnM_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([erQePAKZeZVKcF_query, ShPallyqBFgbit_query, yGHAaqpWxoWhql_query, UPlbIRroQbzKci_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.FZnlPl8hnyOdgnM_1(id));
        features.FVVNmAqhwSDCYjJ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var BmPUlowvCiyLYi_query;
                    BmPUlowvCiyLYi_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FHnpzwcKnx09wyi_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$UumIX10ucauVtopR4R5R6R7S7$isStartFR8CbA1S11.9$FUNsazUJT3ChgmT_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Fillet 13" }
                    fillet(context, id + "FVVNmAqhwSDCYjJ_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([BmPUlowvCiyLYi_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : false, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES, "nonCircularRadius" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value });
                }
            };
        try(features.FVVNmAqhwSDCYjJ_1(id));
        features.FVdFdIY0tv8pdoZ_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    const initialGuessFVdFdIY0tv8pdoZ_1 = { "wSBG6KApGU6j" : [-3.3007402026324234E-4, 0.0045000000000000005, 1.0, 3.6739403974420594E-16, -0.0031699259797367584, 0.0038300740202632426], "cknN2nLXcgF4" : [0.0, 0.0024984218180179596, 0.0, 1.0, -0.0024984218180179596, 0.002001578181982041], "CkcvDfNPmxS1" : [-0.0035000000000000005, 0.0045, 1.0, 0.0, 5.0E-4, -1.0], "cPCm6E6dUae2" : [0.0035000000000000005, 0.0045, 1.0, 0.0, 5.0E-4, -1.0] };
                    {
                    }
                    var AxSSzZaBdnBqbc_query;
                    AxSSzZaBdnBqbc_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FXcFNZGRJmSXdTc_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 14" }
                    var sketch = newSketch(context, id + "FVdFdIY0tv8pdoZ_1", { "sketchPlane" : qUnion([AxSSzZaBdnBqbc_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skLineSegment(sketch, "wSBG6KApGU6j", { "construction" : true, "index" : "1" });
                    skLineSegment(sketch, "cknN2nLXcgF4", { "construction" : true, "index" : "2" });
                    skCircle(sketch, "CkcvDfNPmxS1", { "construction" : false, "index" : "1" });
                    skCircle(sketch, "cPCm6E6dUae2", { "construction" : false, "index" : "2" });
                    {
                        skConstraint(sketch, "wSBG6KApGU6j.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "wSBG6KApGU6j" });
                    }
                    {
                        var jqgUZUGlyMLAvn_query;
                        jqgUZUGlyMLAvn_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$jg1H148Ce1EL",id);
                        skConstraint(sketch, "cknN2nLXcgF4.startSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localEntity1" : "cknN2nLXcgF4.start", "externalEntity2" : qUnion([jqgUZUGlyMLAvn_query]) });
                    }
                    {
                        skConstraint(sketch, "cknN2nLXcgF4.endSnap0", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localEntity1" : "cknN2nLXcgF4.end", "localEntity2" : "wSBG6KApGU6j" });
                    }
                    {
                        skConstraint(sketch, "2ug5uC1Xr4jD", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "cknN2nLXcgF4", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(4.5 * millimeter), 'expression' : "4.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5077656803317374, "labelDistance" : -0.0021346235788536195 * meter });
                    }
                    {
                        skConstraint(sketch, "MXYgy6RxfcRc", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "cknN2nLXcgF4" });
                    }
                    {
                        skConstraint(sketch, "UZbf4uJPQHsq", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "wSBG6KApGU6j", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(7 * millimeter), 'expression' : "7 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4811725036133782, "labelDistance" : -0.0019466160126030444 * meter });
                    }
                    {
                        skConstraint(sketch, "CkcvDfNPmxS1.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "CkcvDfNPmxS1.center", "localSecond" : "wSBG6KApGU6j.start" });
                    }
                    {
                        skConstraint(sketch, "cPCm6E6dUae2.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "cPCm6E6dUae2.center", "localSecond" : "wSBG6KApGU6j.end" });
                    }
                    {
                        skConstraint(sketch, "mIj0RdjFFLzn", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "cPCm6E6dUae2", "localSecond" : "CkcvDfNPmxS1" });
                    }
                    {
                        skConstraint(sketch, "HWZrsPS7zGEp", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "CkcvDfNPmxS1", "length" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "labelRatio" : 3.018199566903972, "labelAngle" : -2.805560823779893 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFVdFdIY0tv8pdoZ_1);
                    skSolve(sketch);
                }
            };
        try(features.FVdFdIY0tv8pdoZ_1(id));
        features.FNtCB0bW35VmaM4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var ncngTHeZUReRCa_query;
                    ncngTHeZUReRCa_query = qSketchRegion(id + "FVdFdIY0tv8pdoZ_1", true);
                    var lMBJegsKfrqlGF_query;
                    lMBJegsKfrqlGF_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 11" }
                    extrude(context, id + "FNtCB0bW35VmaM4_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([ncngTHeZUReRCa_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([lMBJegsKfrqlGF_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FNtCB0bW35VmaM4_1(id));
        features.FP01BrTYKez1su1_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var ildysWadOcwKnN_query;
                    ildysWadOcwKnN_query=qCompressed(1.0,"&22f$eJxlkM1ymzAUhV9GXSaDsInNEoRI1MSyK1En7oYRkhqrMYhg4Z88fQXMdCbNTrp3zjnfud/SCPzodXddRbwCSnfmpFXe2ToJUeBnMATKHEVdmddeOGObTDiRwFX4dVNcW83hDKwZuSc0eSozvME0wxTteAxsZ15NIw7HBI7GAujGGXcdVKkA+N+HzwHO7rGn2Zujs900XALEcFKQNfUL2+pujCQqDQFRCeQQ3t6B/KFpP87ysbkE8flqSng2nV63Pv19qDgaKcAfcYEeSkwLUuy4Bsc37eR+AiCKS2/0s6/JCwx6KfptZZ2zNYvQwpPlCcJswZYsRnJKXYJ8u6V18r4/8wzt/nwvoW1zczhox6RvmT75G5SDbqjN4HA7FrIZm0+HYBG7++x4o72lyhXZBe60bJX9VUImmWKaS4De5Cn7TTf1hUMvhfPP2hjk1KE0qJ5n0bYWq/lAgy+u65Uecfgz3hQjzn/BN1DfLry+svagRWPbdHp4VQwILTDjGBV/AXc+s78=",id);
                    var zxjQLQNMhlHPUZ_query;
                    zxjQLQNMhlHPUZ_query=qCompressed(1.0,"&22f$eJxlkEFTgzAUhP9MPOoQWtpyhBA0amlNsFovTEgyNloI0mBbf70BZpxRb8l7s7vfvos4AA+das/LgJVAqlZ/Kpm2pop85LkZ9IHUB16V+rXjVps64ZZHcOn/3+TnRjE4AStKrkkW3RcJXuMswRnashCYVr/qmu8PERyMOVC11fbcq2IO8M+HTQFOrrGj2emDNe04XABEcZSTVeYWplHtEElk7AMiI8ggvJqB9KZuvo7irj554fGsC3jUrVo1Lv2jrzgYScDucI5uCpzlJN8yBQ7vyordCEAkE87osavIM/Q6wbtNaaw1FQ3Q3JGlEcJ0Thc0RGJMXYB0s8mq6GN3ZAnavt0W0DSp3u+VpcK1jO/dDYpe19emsL8d9emETsdD0IDOfjteKmcpU0m2nv1cNNK8FJAKKqliAog1qmZ4Jh+58p0UTn9rQ5BmFsVe+TQJNhVfTnsafLJtJ9WAw57wOh9w/gRfQnU1d/rSmL3itWni8eFUISBZjinDKP8GQFizTA==",id);
                    annotation { "Feature Name" : "Chamfer 6" }
                    chamfer(context, id + "FP01BrTYKez1su1_1", { "entities" : qUnion([ildysWadOcwKnN_query, zxjQLQNMhlHPUZ_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FP01BrTYKez1su1_1(id));
        features.FxeVEzXKMBHfg8b_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var VavpRYnbSCBXJG_query;
                    VavpRYnbSCBXJG_query=qCompressed(1.0,"&2c4$eJx9UluTmjAU/jOnjzgEBOURYljpVrQJuvWJiZCVTIVQCHXdX78Bu51eZvaBDMk53+0knyIPvg6iu208doJSdPKnKONO1aGD7Y1HbbP6DDlQyp7XJ3keuJaqWXHNQ7Rx/q9kt1Yw5MKWJg9JGn7JV2RH0hVJ8ZEFoDp5lg2/9OF8pGccRKOlvo2oiAP5vWFzIKsHYjxVstequx8uAVMSZsk2NQXVim6STMrIgaQMEUNo5kMc2P6N+jg41lW1XOfoKjuxbY36jzHoRFQCeyQZXuckzZLsyAT034UuqruBpGSFIVpd6mhZdJphXp2U1qqeRuJRny7okgb0RAtaUsEs5M5c0Kr9oD6Hi3jWHzR4YGZTaerhhQkfh5iMTWwBsmeadzqjAS7uGQOInUPqXaWdXr3D0zrNkWrJi+6GUtBinFK4yycGjyJ+15qwFhKzhYGflLoI3qg2uv8Y0Bzwdnec/KHxZqlDXToP0d+O3x1YAuJ1075ei8fmxQ6uN5mjX1mKmYV82A918g3ZQ8GHw78uRjx6hnif9vx1/zlzcXWus5HAvAf2RHbZu/k/VS2HzyzHMZ8LpjOAJM0IZQRnb/Bs3EY=",id);
                    annotation { "Feature Name" : "Chamfer 7" }
                    chamfer(context, id + "FxeVEzXKMBHfg8b_1", { "entities" : qUnion([VavpRYnbSCBXJG_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FxeVEzXKMBHfg8b_1(id));
        features.F2RdrWqXyqiXJBy_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var YuhirKCuYPrwBy_query;
                    YuhirKCuYPrwBy_query=qCompressed(1.0,"&207$eJx9UMFygjAU/JnXYx2jBuUIISrTijZh7HhiAkklUzU0xFr/vgFmeumMt7zs2923+xRjeLsqe99gXoJUVn8rubTmTMabgKMJSN2Kc6mPV+G0uSTCiQhtJv+R/N4ojqawZekqzaLXIqE7miU0IwcegrH6qC/i1EYzL4y5AHVx2t07ViyA/g18BjRZUX9LrVtn7PC5AMJolKfbzAOmUba3TGU8gVRGiCM0CmAZjoM7C0h4ONf1Yl2gm7Zq23j3ry5gLySBv9CcrAua5Wl+4AraT+WqejgglbzyQsnpHC8q6zgRdWmc68vADLOAzdmChaxkFZNM8Wc0HU3BmeYBPoOT+nAPFjD4bmrHMJn78MuI0G6Jz0G33AnrchaSasgYwnKyz/BNj7Mb3r+vswKZhv44e5WKVV1L0a7oFTBDYvDquc9IjeaeXhpzUuJimnh4eNIMyHZ3+AVPpKaW",id);
                    var KMRPdcqlTZLPjN_query;
                    KMRPdcqlTZLPjN_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$3toV5mC8pmYhR4C6S4$FACER6R7R8CbA1S11.9$F49oEu3hjAASLJK_1opExtrudeRbSa$SWEPT_FACE",id);
                    var qyOkvsorPwTXEm_query;
                    qyOkvsorPwTXEm_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$Fcjmk8kpkXtQDvl_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$9yBnESDv2zbNR4C6S4$FACER6R7R8CbA1S11.9$F49oEu3hjAASLJK_1opExtrudeRbSa$SWEPT_FACE",id);
                    annotation { "Feature Name" : "Draft 1 hotswap holes" }
                    draft(context, id + "F2RdrWqXyqiXJBy_1", { "draftFeatureType" : DraftFeatureType.NEUTRAL_PLANE, "neutralPlane" : qUnion([YuhirKCuYPrwBy_query]), "draftFaces" : qUnion([KMRPdcqlTZLPjN_query, qyOkvsorPwTXEm_query]), "pullDirectionEntity" : qUnion([]), "partingEdges" : qUnion([]), "hintFaces" : qUnion([]), "partingLineSides" : PartingLineSides.ONE_SIDED, "alongPull" : true, "angle" : { 'value' : try(5 * degree), 'expression' : "5 deg" }.value, "pullDirection" : true, "secondAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondPullDirection" : true, "tangentPropagation" : true, "referenceEdgePropagation" : true, "reFillet" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.F2RdrWqXyqiXJBy_1(id));
        features.FdFWkRVqH7zdgDY_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFdFWkRVqH7zdgDY_1 = { "shihXFCNfhgJ.bottom" : [0.001999336879993669, 0.0065000000000000014, 1.0, 0.0, -0.00849933687999367, 0.0045006631200063315], "shihXFCNfhgJ.top" : [0.0, -0.0065, 1.0, 0.0, -0.006500000000000002, 0.006499999999999997], "shihXFCNfhgJ.left" : [-0.006500000000000002, -0.0010808399256387923, -1.8369701987210297E-16, -1.0, -0.007580839925638794, 0.005419160074361207], "shihXFCNfhgJ.right" : [0.006499999999999999, -0.0010808399256387923, -1.8369701987210297E-16, -1.0, -0.007580839925638794, 0.005419160074361207], "shihXFCNfhgJ.middle" : [0.0, 1.220911626409954E-19], "9EqNO9SOB2Tl.bottom" : [-1.7267819001661199E-4, 0.007250000000000001, 1.0, 0.0, -0.007077321809983388, 0.007422678190016615], "9EqNO9SOB2Tl.top" : [0.0, -0.007250000000000001, 1.0, 0.0, -0.007250000000000003, 0.007250000000000001], "9EqNO9SOB2Tl.left" : [-0.007250000000000001, 5.000000000000015E-4, -1.8369701987210297E-16, -1.0, -0.00675, 0.0077500000000000025], "9EqNO9SOB2Tl.right" : [0.007250000000000003, 5.000000000000001E-4, -1.8369701987210297E-16, -1.0, -0.006750000000000001, 0.007750000000000002], "9EqNO9SOB2Tl.middle" : [0.0, 1.220911626409954E-19] };
                    {
                    }
                    var jSujdwPsFWBBCN_query;
                    jSujdwPsFWBBCN_query=qCompressed(1.0,"&207$eJx9UMFygjAU/JnXYx2jBuUIISrTijZh7HhiAkklUzU0xFr/vgFmeumMt7zs2923+xRjeLsqe99gXoJUVn8rubTmTMabgKMJSN2Kc6mPV+G0uSTCiQhtJv+R/N4ojqawZekqzaLXIqE7miU0IwcegrH6qC/i1EYzL4y5AHVx2t07ViyA/g18BjRZUX9LrVtn7PC5AMJolKfbzAOmUba3TGU8gVRGiCM0CmAZjoM7C0h4ONf1Yl2gm7Zq23j3ry5gLySBv9CcrAua5Wl+4AraT+WqejgglbzyQsnpHC8q6zgRdWmc68vADLOAzdmChaxkFZNM8Wc0HU3BmeYBPoOT+nAPFjD4bmrHMJn78MuI0G6Jz0G33AnrchaSasgYwnKyz/BNj7Mb3r+vswKZhv44e5WKVV1L0a7oFTBDYvDquc9IjeaeXhpzUuJimnh4eNIMyHZ3+AVPpKaW",id);
                    annotation { "Feature Name" : "Sketch 18" }
                    var sketch = newSketch(context, id + "FdFWkRVqH7zdgDY_1", { "sketchPlane" : qUnion([jSujdwPsFWBBCN_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skLineSegment(sketch, "shihXFCNfhgJ.bottom", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "shihXFCNfhgJ.top", { "construction" : false, "index" : "2" });
                    skLineSegment(sketch, "shihXFCNfhgJ.left", { "construction" : false, "index" : "3" });
                    skLineSegment(sketch, "shihXFCNfhgJ.right", { "construction" : false, "index" : "4" });
                    skPoint(sketch, "shihXFCNfhgJ.middle", { "construction" : true, "index" : "1" });
                    skLineSegment(sketch, "9EqNO9SOB2Tl.bottom", { "construction" : false, "index" : "5" });
                    skLineSegment(sketch, "9EqNO9SOB2Tl.top", { "construction" : false, "index" : "6" });
                    skLineSegment(sketch, "9EqNO9SOB2Tl.left", { "construction" : false, "index" : "7" });
                    skLineSegment(sketch, "9EqNO9SOB2Tl.right", { "construction" : false, "index" : "8" });
                    skPoint(sketch, "9EqNO9SOB2Tl.middle", { "construction" : true, "index" : "2" });
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "1", "name" : "", "localMidpoint" : "shihXFCNfhgJ.middle", "localEntity1" : "shihXFCNfhgJ.top.start", "localEntity2" : "shihXFCNfhgJ.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "2", "name" : "", "localMidpoint" : "shihXFCNfhgJ.middle", "localEntity1" : "shihXFCNfhgJ.top.end", "localEntity2" : "shihXFCNfhgJ.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "1", "name" : "", "localFirst" : "shihXFCNfhgJ.top", "localSecond" : "shihXFCNfhgJ.left" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "1", "name" : "", "localFirst" : "shihXFCNfhgJ.bottom", "localSecond" : "shihXFCNfhgJ.top" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "2", "name" : "", "localFirst" : "shihXFCNfhgJ.left", "localSecond" : "shihXFCNfhgJ.right" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "shihXFCNfhgJ.top" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "shihXFCNfhgJ.bottom.start", "localSecond" : "shihXFCNfhgJ.left.start" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "shihXFCNfhgJ.bottom.end", "localSecond" : "shihXFCNfhgJ.right.start" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "shihXFCNfhgJ.top.start", "localSecond" : "shihXFCNfhgJ.left.end" });
                    }
                    {
                        skConstraint(sketch, "shihXFCNfhgJ.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "shihXFCNfhgJ.top.end", "localSecond" : "shihXFCNfhgJ.right.end" });
                    }
                    {
                        var inMqhupkaewJKE_query;
                        inMqhupkaewJKE_query=qCompressed(1.0,"&324$eJx9Ul1zojAU/TPZRx2DgPDIR6hYRZuw7frEBAglFQjGWNd/vwHtdmc70wdm4N577jn3cH74Fng6M3nd2CQHecO6kpWRFK0Hg9nG0rWSSf5+rxlDDQ8dm0ADlPxE25y/nqniogupoh7cGF876bVnBM7BFscPceKtsxDtUBKiJNgTFwjJX3lHm5NnjpQUsE5xdR1QPgXo7wcxAQofkNZU85MS8lZ0QICRl8bbRDdEz+RIGZe+AeLSgwTCqQ0id2ZfsR24+7aunWUGL1yyba/Zj8Px46ISkEeUBssMJWmc7gkDpwNTRX0TEJek0IvCpvWdQioS0DoXSol2tMTGC+xgF1Nc4BIzXJEJNKdzoET/Td8EDavUNwMW0N7USgt39PGRF6BhiCwAPxFFpUoxDe43uiAynhPrwmfJxXp+WSYZFD36reS5ZLgcXPJ22bjBxjC/cY3YCaymCw3PhWgY7UTv3140yATBdrcf9RnDn8VzbGLrloxPxR8KJhWIirf24Bz6wy/1FL43GbzfUoDeXMvj6tJfSvLzfwUD1piByHQFOs/rN88j69XjANZZIC9ol34I/5dxYlANm+vHBHrSBXGSIkxQkH4GOe6U8CA2zK9qtV9xdeQpqherBtWzcPArqGlbMTkS+2sd0WwI3B9nyfwn",id);
                        skConstraint(sketch, "shihXFCNfhgJ.middle.positionSnap0", { "constraintType" : ConstraintType.CONCENTRIC, "index" : "1", "name" : "", "localFirst" : "shihXFCNfhgJ.middle", "externalSecond" : qUnion([inMqhupkaewJKE_query]) });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.mid1", { "constraintType" : ConstraintType.MIDPOINT, "index" : "3", "name" : "", "localMidpoint" : "9EqNO9SOB2Tl.middle", "localEntity1" : "9EqNO9SOB2Tl.top.start", "localEntity2" : "9EqNO9SOB2Tl.bottom.end" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.mid2", { "constraintType" : ConstraintType.MIDPOINT, "index" : "4", "name" : "", "localMidpoint" : "9EqNO9SOB2Tl.middle", "localEntity1" : "9EqNO9SOB2Tl.top.end", "localEntity2" : "9EqNO9SOB2Tl.bottom.start" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.perpendicular", { "constraintType" : ConstraintType.PERPENDICULAR, "index" : "2", "name" : "", "localFirst" : "9EqNO9SOB2Tl.top", "localSecond" : "9EqNO9SOB2Tl.left" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.parallel.1", { "constraintType" : ConstraintType.PARALLEL, "index" : "3", "name" : "", "localFirst" : "9EqNO9SOB2Tl.bottom", "localSecond" : "9EqNO9SOB2Tl.top" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.parallel.2", { "constraintType" : ConstraintType.PARALLEL, "index" : "4", "name" : "", "localFirst" : "9EqNO9SOB2Tl.left", "localSecond" : "9EqNO9SOB2Tl.right" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.horizontal", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "2", "name" : "", "localFirst" : "9EqNO9SOB2Tl.top" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.corner0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "5", "name" : "", "localFirst" : "9EqNO9SOB2Tl.bottom.start", "localSecond" : "9EqNO9SOB2Tl.left.start" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.corner1", { "constraintType" : ConstraintType.COINCIDENT, "index" : "6", "name" : "", "localFirst" : "9EqNO9SOB2Tl.bottom.end", "localSecond" : "9EqNO9SOB2Tl.right.start" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.corner2", { "constraintType" : ConstraintType.COINCIDENT, "index" : "7", "name" : "", "localFirst" : "9EqNO9SOB2Tl.top.start", "localSecond" : "9EqNO9SOB2Tl.left.end" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.corner3", { "constraintType" : ConstraintType.COINCIDENT, "index" : "8", "name" : "", "localFirst" : "9EqNO9SOB2Tl.top.end", "localSecond" : "9EqNO9SOB2Tl.right.end" });
                    }
                    {
                        skConstraint(sketch, "9EqNO9SOB2Tl.middle.positionSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "9", "name" : "", "localFirst" : "9EqNO9SOB2Tl.middle", "localSecond" : "shihXFCNfhgJ.middle" });
                    }
                    {
                        skConstraint(sketch, "NWLnrrUyOJJG", { "constraintType" : ConstraintType.EQUAL, "index" : "1", "name" : "", "localFirst" : "9EqNO9SOB2Tl.bottom", "localSecond" : "9EqNO9SOB2Tl.left" });
                    }
                    {
                        skConstraint(sketch, "o8qleUwc6ZkA", { "constraintType" : ConstraintType.EQUAL, "index" : "2", "name" : "", "localFirst" : "shihXFCNfhgJ.left", "localSecond" : "shihXFCNfhgJ.bottom" });
                    }
                    {
                        skConstraint(sketch, "jdWw8a7Lbm1a", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "9EqNO9SOB2Tl.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(14.5 * millimeter), 'expression' : "14.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.20654292909316238, "labelDistance" : -0.002407718449831009 * meter });
                    }
                    {
                        skConstraint(sketch, "Vu2ezqkQGD1R", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "shihXFCNfhgJ.bottom", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(13 * millimeter), 'expression' : "13 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : -0.3038569545147719, "labelDistance" : -0.005347200772531867 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFdFWkRVqH7zdgDY_1);
                    skSolve(sketch);
                }
            };
        try(features.FdFWkRVqH7zdgDY_1(id));
        features.FfBu5ATXTZE4vDD_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var bvSPHlAkAviEYH_query;
                    bvSPHlAkAviEYH_query = qSketchRegion(id + "FdFWkRVqH7zdgDY_1", true);
                    var LbvajBSMUNDRmH_query;
                    LbvajBSMUNDRmH_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FBNpUm7q8ZsOdq8_0wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$L6KiyHg8pq9pC0M5R5R6R7R8R9CcA1S11.-e$FwvqdfAxyvvSiJB_0RcRdReSc.6$QFovy6bK8UNRbottomR5C7S4$FACER7R8R9CcA1S11.7$FKN7UVAxyuWh4OM_1opSweepRcSa$SWEPT_FACER5R18R7R8R9CcA1S-1a.7.9$booleanopBooleanRcS4$COPY",id);
                    var srJLctVnSpgVtZ_query;
                    srJLctVnSpgVtZ_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 13" }
                    extrude(context, id + "FfBu5ATXTZE4vDD_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([bvSPHlAkAviEYH_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([LbvajBSMUNDRmH_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : true, "offsetDistance" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([srJLctVnSpgVtZ_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FfBu5ATXTZE4vDD_1(id));
        features.FzdRpZrTnWAaiFn_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var MaMIyAQpbGuSRk_query;
                    MaMIyAQpbGuSRk_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdFWkRVqH7zdgDY_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$9EqNO9SOB2TltopC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FfBu5ATXTZE4vDD_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var rLbtShgZmAVbdL_query;
                    rLbtShgZmAVbdL_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdFWkRVqH7zdgDY_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$9EqNO9SOB2TltopC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FfBu5ATXTZE4vDD_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var XYGszOxWVvvamm_query;
                    XYGszOxWVvvamm_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdFWkRVqH7zdgDY_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9EqNO9SOB2TlbottomC0M5R4R5R6R7R8RaRbRcRdS-12.5$rightR4R5R6R7R8CbA1S11.9$FfBu5ATXTZE4vDD_1opExtrudeRbSa$SWEPT_EDGE",id);
                    var iKppuZGwioUqHu_query;
                    iKppuZGwioUqHu_query=qCompressed(1.0,"%B5$QueryM5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA2C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FdFWkRVqH7zdgDY_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.6$9EqNO9SOB2TlbottomC0M5R4R5R6R7R8RaRbRcRdS-12.4$leftR4R5R6R7R8CbA1S11.9$FfBu5ATXTZE4vDD_1opExtrudeRbSa$SWEPT_EDGE",id);
                    annotation { "Feature Name" : "Fillet 16" }
                    fillet(context, id + "FzdRpZrTnWAaiFn_1", { "filletType" : FilletType.EDGE, "entities" : qUnion([MaMIyAQpbGuSRk_query, rLbtShgZmAVbdL_query, XYGszOxWVvvamm_query, iKppuZGwioUqHu_query]), "side1Face" : qUnion([]), "side2Face" : qUnion([]), "centerFaces" : qUnion([]), "tangentPropagation" : true, "blendControlType" : BlendControlType.RADIUS, "crossSection" : FilletCrossSection.CIRCULAR, "radius" : { 'value' : try(0.75 * millimeter), 'expression' : "0.75 mm" }.value, "width" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "rho" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "magnitude" : { 'value' : try(0.5), 'expression' : "0.5" }.value, "defaultsChanged" : true, "isAsymmetric" : false, "otherRadius" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipAsymmetric" : false, "isPartial" : false, "startPartialType" : EndTypePartialFillet.PERCENTAGE, "startPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "startPartialEntity" : qUnion([]), "partialFirstEdgeTotalParameter" : { 'value' : try(0.01), 'expression' : "0.01" }.value, "partialOppositeParameter" : true, "useTrimmedFirstBound" : false, "secondBound" : false, "endPartialType" : EndTypePartialFillet.PERCENTAGE, "endPartialOffset" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endPartialEntity" : qUnion([]), "useTrimmedSecondBound" : false, "partialSecondEdgeTotalParameter" : { 'value' : try(0.99), 'expression' : "0.99" }.value, "isVariable" : false, "vertexSettings" : [], "pointOnEdgeSettings" : [], "smoothTransition" : false, "allowEdgeOverflow" : true, "keepEdges" : qUnion([]), "smoothCorners" : false, "smoothCornerExceptions" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES, "nonCircularRadius" : { 'value' : try(0.75 * millimeter), 'expression' : "0.75 mm" }.value });
                }
            };
        try(features.FzdRpZrTnWAaiFn_1(id));
        features.FkQv2KI8Nnz5VTx_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var sVXlMPnmHMuLuY_query;
                    sVXlMPnmHMuLuY_query=qCompressed(1.0,"&315$eJx9Ul1zojAU/TN3H3UMgsAjH6GlrmATrLUvDJIgTNXwEbTur9+gs247O92HZJLce8895+T+cA147nl7WRh0C4y31YmzoBUHR/MmC4NMhp0iDVjVZYdtteszWYmjn8nMQQvt30hyqTlFU4hJ+BBGzs/Ux0sc+TjyNtQG0Va76pjtuxs8zYAfZSUvQ5WbAb5fqA7Yf8CKU1l1UrS3Rws8gp0kjCMVEDVvry1D5moQMgdRhMYzCNyoXh3MxnrrYtZY6eRctTyuVfdmEHoFYkDnOPEeUxwlYbKhHLp3LvPyRiBkNAcPHYtc6+xNv19erTDIjJjEIraX31qNOATnU8MK5+NyOtHqyU0nJCeMcJqPdXgOxOky286tVUT2vJDE8EwlK3A8/BXHhGAemasXBdOvSz1epEjU9Mx5TXLlEF3jZZJeywyCrE+1I5SNzbENWyH2PDuK2r0dVJkOXrzcKN4zgoaPIhqZEt3Rv1fCgvU7eWkezV9s529SdFcyg66sytfAi4py97QVUorDVxiiaffsKdi4iWKbxq6W7KWov0sdaeZ4hEz4X9wANS+lvOumJlQdlVkrg7/kbQgKtzec5DV5w/rJ9wf78Idse8aVE2pmnOUf+z7rHmlcERhWASrPhjBKMKHYS34DQer1qw==",id);
                    annotation { "Feature Name" : "Chamfer 12" }
                    chamfer(context, id + "FkQv2KI8Nnz5VTx_1", { "entities" : qUnion([sVXlMPnmHMuLuY_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.TWO_OFFSETS, "width" : { 'value' : try(0.25 * millimeter), 'expression' : "0.25 mm" }.value, "width1" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(0.25 * millimeter), 'expression' : "0.25 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FkQv2KI8Nnz5VTx_1(id));
        features.FLltGaLicVk0MWs_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFLltGaLicVk0MWs_1 = { "0BdrIZq7Wjrc" : [-0.009000000000000001, 0.004, 1.0, 6.123233995736766E-17, 0.00175, -1.0], "U5odaMIEs8wC" : [-0.009000000000000001, 0.004, 0.0, 1.0, 0.002, 0.001] };
                    {
                    }
                    var VwHwTjzphJSFYc_query;
                    VwHwTjzphJSFYc_query=qCompressed(1.0,"&4ec$eJx9U8uWojAU/JnMUg/hIbgEBKVFwAS1deMBiUqrBCGiztdPwGntl72AA9y6t+pWhT+GAsYnUlxHHRyDhBRpRRK7oAdTGCkYiiBJy+gQp5tTxFKa9SIW6XAkfq+E15xgKAEfOX3H091lzwosr2d55hx3AS3STZpF+1KHzeAIkIyl7Fp3GRGw7i9YBlavb3Et27RktLh91ICJLD10fI8XaE6KhtJJDBE4iQ4xhO0OsBdjgXaqixKIp1IbLuE5LYifc/ZjvWAzKAF4aIXmYGl5oRPOMQHljrDV9ibASfAKGGvtOKPobSIGHlJMlSuyddNCKtJQ11zd2LrADuI88DN6LW0pe5OXkObWhRWnhKAVXw/PrCBcNo2wNgyJfInQD3zX78/5Y7N+Skpd4X503jFIQrIu1w4hBXU+U7YIsM/VMVnrl2tV4fTFWApohRJE8IpvP7Zpde3EQ23ioZgydkvwMQbB1X90CyZtCTCa/waQwZ6s2W8IBfBMt4yXoVzXsQrSErOoYOEH0ZDncula3SKTD326rTy3Vl0HqgeNPQ2F0Nw/miA+N8Hw8slBPWqL0k+O2sMEwORrPl1310MlsJAo35U92lVgDz11MuUWnmZb2R/VseEzITkfAtWvHS0xaas865jSPYkymhu3B76ADEw/mH+TLX1xTCR3dfoE22U1/pvpOxdJws8CNWC7lwV1pP1qpw3GM7EWaKf7PWHNsTJc/k+9+/b52HS+UMd35l0RrNX5oJrZwuApaPMa9nsxGqjlNnoKehFmTrRRX6vD4PIUhO3QYK5yXkinA4LCU9xl2p9PHbrH+HXzsELU7PqkdThMjL/5C5GcfLDthvshOKi0W5LALwi4bwrAgeuE/wCwe36v",id);
                    annotation { "Feature Name" : "Sketch 19" }
                    var sketch = newSketch(context, id + "FLltGaLicVk0MWs_1", { "sketchPlane" : qUnion([VwHwTjzphJSFYc_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                    skCircle(sketch, "0BdrIZq7Wjrc", { "construction" : true, "index" : "1" });
                    skEllipse(sketch, "U5odaMIEs8wC", { "construction" : false, "index" : "1" });
                    {
                        skConstraint(sketch, "LKIgJVnJ7dt8", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "0BdrIZq7Wjrc", "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "labelRatio" : 4.284010292785214, "labelAngle" : 2.9153176197470145 * radian });
                    }
                    {
                        var bFQglWhODeLvtB_query;
                        bFQglWhODeLvtB_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "pZmcJofvQ7o4", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([bFQglWhODeLvtB_query]), "localSecond" : "0BdrIZq7Wjrc.center", "direction" : DimensionDirection.VERTICAL, "length" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.4774826746618018, "labelDistance" : -0.01319197565317154 * meter });
                    }
                    {
                        var DwdKnvSsvLNUuG_query;
                        DwdKnvSsvLNUuG_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S6.7$OriginpointOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "KPhdG03IFldX", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "externalFirst" : qUnion([DwdKnvSsvLNUuG_query]), "localSecond" : "0BdrIZq7Wjrc.center", "direction" : DimensionDirection.HORIZONTAL, "length" : { 'value' : try(9 * millimeter), 'expression' : "9 mm" }.value, "alignment" : DimensionAlignment.ANTI_ALIGNED, "labelRatio" : 0.5557196373763656, "labelDistance" : -0.005001684185117483 * meter });
                    }
                    {
                        skConstraint(sketch, "U5odaMIEs8wC.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "U5odaMIEs8wC.center", "localSecond" : "0BdrIZq7Wjrc.center" });
                    }
                    {
                        skConstraint(sketch, "U5odaMIEs8wC.majorAxisSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "U5odaMIEs8wC" });
                    }
                    {
                        skConstraint(sketch, "j3o43YvoaiSl", { "constraintType" : ConstraintType.MAJOR_DIAMETER, "index" : "1", "name" : "", "localFirst" : "U5odaMIEs8wC", "length" : { 'value' : try(4 * millimeter), 'expression' : "4 mm" }.value, "labelRatio" : 0.5135447394684741, "labelDistance" : 0.005461440538624048 * meter });
                    }
                    {
                        skConstraint(sketch, "Rd58NhIqd2oc", { "constraintType" : ConstraintType.MINOR_DIAMETER, "index" : "1", "name" : "", "localFirst" : "U5odaMIEs8wC", "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "labelRatio" : 0.9629900836503057, "labelDistance" : -0.003010671342997936 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessFLltGaLicVk0MWs_1);
                    skSolve(sketch);
                }
            };
        try(features.FLltGaLicVk0MWs_1(id));
        features.Fy5oXIWjFdKBDr0_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var qggwolxxYsKtaP_query;
                    qggwolxxYsKtaP_query = qSketchRegion(id + "FLltGaLicVk0MWs_1", true);
                    var KXqJCFlgsEzpGZ_query;
                    KXqJCFlgsEzpGZ_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 14" }
                    extrude(context, id + "Fy5oXIWjFdKBDr0_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([qggwolxxYsKtaP_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.BLIND, "oppositeDirection" : false, "depth" : { 'value' : try(18.5 * millimeter), 'expression' : "18.5 mm" }.value, "endBoundEntityFace" : qUnion([]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : true, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(10 * millimeter), 'expression' : "10 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([KXqJCFlgsEzpGZ_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.Fy5oXIWjFdKBDr0_1(id));
        features.FsIKfGHXsQeYJrc_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vAmIbRVoibHQXo_query;
                    vAmIbRVoibHQXo_query=qCompressed(1.0,"&59b$eJx9U8uWqjAQ/JncpXMID8ElICgjAiYooxsPj6iMjyBE1Pv1N+Bc5+ks4AS6uqu6uvPHUMDkRMrrWMEJyEiZ1ySzS7rXRVMYd5HA3wqGIsjyKt4n+foUs5we+jGLdTgWv0fCa0EwlICPnIHj6e6ybwWW17c8c457gJb5Oj/Eu0qHbeEYkAPL2bXJMmJg3T+wDKz+wOKaNnnFaHn7qQETWXro+B4P0IKULaWTGSJwMh1iCJ+6wF5MBNqtL0ognipttITnvCR+wdmPTaNtoQzgkRWaw6XlhU44xwRUW8LSzU2Ak+EUGCvtGFH0OhUDDymmyhXZumkhFWmoZ6Y3th6wg6QI/AO9VrZ0eJWXkBbWhZWnjKCUt4cjKwiXbSJsDEMibyL0A9/1B3N+bNvPSaUrrd1vGCQhWZcbh5CCup8pOwTY5/qYrfTLta5x/mwsBZSiDBGc8u4nNq2v3WSkTT2UUMbo/nMZBNM3dAdmTxJgtPgNIIMdWbHfEArgM90wHoZyE8cqyCvM4pKFH0RDPpdLz+qVB3k/oJvacxvVzUD1oLWnpWi37ZMJ4mMTDK+Y7tWjtqj87Ki9mwCYfC1mq95qpAQWEuW7svd0FdgjT53OuIWnaCP742Zs+ExIwYtA9WtGR8yeVD7rhNIdiQ+0MG4H3oAMTD+Yf5MtfXFMJHd1+hTbVT35e9C3LpKEnwVqwHYvC+pIu3SrDSeR2Ai0892OsHatDJffqf++fV6b7hfq5M68LYOVOh/WkS0MH4LWL+Ggn6ChWm3ih6BnIXLitfpS74eXhyBshwZzlfNCOu0RFB7iLrPBfObQHcYv63crRM1uNq3LYWLyzV+I5OyDbTfcD4ODylNHEvgDAfdNAThwnfB7tcdL5u7YIHbzdLYVxlG1hHfVgpGVzuKoRq9l+sMA24W/KvTFiV7tbGT0S6FNbjV+5OnI0keJPeB4oYWwZYb/AIFXrxg=",id);
                    annotation { "Feature Name" : "Chamfer 9" }
                    chamfer(context, id + "FsIKfGHXsQeYJrc_1", { "entities" : qUnion([vAmIbRVoibHQXo_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(0.4 * millimeter), 'expression' : "0.4 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FsIKfGHXsQeYJrc_1(id));
        features.FDmpOGAcW7LwAUF_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var vZkwpkvCsEHSMl_query;
                    vZkwpkvCsEHSMl_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLltGaLicVk0MWs_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$0BdrIZq7WjrcR4R5R6R7S7$isStartTR8CbA1S11.9$Fy5oXIWjFdKBDr0_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 15" }
                    chamfer(context, id + "FDmpOGAcW7LwAUF_1", { "entities" : qUnion([vZkwpkvCsEHSMl_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FDmpOGAcW7LwAUF_1(id));
        features.FP7dPEhSJk2UEr4_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var fHSgJZYJmYrtfB_query;
                    fHSgJZYJmYrtfB_query=qCompressed(1.0,"%B5$QueryM6S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FLltGaLicVk0MWs_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$0BdrIZq7WjrcR4R5R6R7S7$isStartFR8CbA1S11.9$Fy5oXIWjFdKBDr0_1opExtrudeRbS8$CAP_EDGE",id);
                    annotation { "Feature Name" : "Chamfer 16" }
                    chamfer(context, id + "FP7dPEhSJk2UEr4_1", { "entities" : qUnion([fHSgJZYJmYrtfB_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FP7dPEhSJk2UEr4_1(id));
        features.FMAw49CdBxvw5fw_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var zNWBaUfTCLPyxQ_query;
                    zNWBaUfTCLPyxQ_query=qCompressed(1.0,"&3e0$eJx1k1t7ojAQhv9M9rI+JIrIJYegrAo0oZ5ufCKkGouGQrT67xtw2922611Ivpl5v5nhl2uCxxOvrtM+3YCcV+LM86CSBwd5hr6DCOSiZoeN2J6YEvLoM8UcOEU/X9JrySnsgpiEwzByJmsfJzjyceQtqQ1kJbbiyIra6evEJmWAH5VQ1ybKZQB/ftAewP4Qa5qdqJWsbpcD4BHspGEc6QdZ8qotGeYuAmHuQAphpw+C1aMh++eLmaBTPRiv4ZuoeFzq6q+NxTZRDugYp95ojaM0TJeUg/qFq2x3AwhzmoGXKnm2lqPzPDBGDSsxSZ9YZEBssiEZyQnXou0iHfobMrLqHbsr+m3MQ7a1FufD6HJXRIPUVRPzbdU9He6K3OfB61yS/RNKoruiy2y4nIWyoHSxJaZn6VYGjocbHbWAqKlilUqJ7WW3jtkgSDZlEh/ltQ66x31vDWWJL6o65ZxkTc+dZN1kaCvCZuwEkS7pOfArw0fCBw6CSaGGbCKy2Ysxnddr+En3ZMqcTUNcD948HQr5t1iYgeBqykU43wf52PUrownWi0LnOElbjg8GjZbGSTyJh0t9bBdJ8Lpd2W+cBBr/1CKowUH5Dx267weOH0+r1/7+KpZy1fvrp9MFibWzmW877j5JlCy/zaVr/ZE+ILvTAwV/Vv+xPQDBOIoovmAvwcEMRc0MAlEUXLXm3Yn+h27mv+I9INSx9Ag3UhacHWXp3g46ygZhlGJCsZe+A4HCMhk=",id);
                    annotation { "Feature Name" : "Chamfer 17" }
                    chamfer(context, id + "FMAw49CdBxvw5fw_1", { "entities" : qUnion([zNWBaUfTCLPyxQ_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FMAw49CdBxvw5fw_1(id));
        features.F38Y7hO7iQAM14g_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var EIhWieKiGZEIYJ_query;
                    EIhWieKiGZEIYJ_query=qCompressed(1.0,"&59b$eJx9U9mWojAQ/ZnMo30Ii+AjYFBGBExQ237xsESlXYIQUefrJ2CPvToPcAJ1q+6tW5VflgYmJ1pexxpJQEbLvKaZU7K9KdvSuIsl8dYIlEGWV/E+ydenmOfs0I95bMKx/D0SXQtKoAIC7A5c3/SWfRQiv498e0F6gJX5Oj/Eu8qEbeEY0APP+bXJsmKA7h9EBag/QELTJq84K28/DWBjZEZu4IsAK2jZUrqZJQM3MyGB8KkLnJeJxLr1RQvlU2WMlvCclzQoBPuxabQtlAEyQpE9XCI/cqMFoaDaUp5ubgLcjKTAWhnHOcOvUzn0sWbrQpFj2gjr2MA9O72x9YATJkUYHNi1cpTDq7qErEAXXp4yilPRHpmjMFq2ibAxDMuiiSgIAy8YLMSxbT+nlam1dr9hsIJVU20cwhrufqbsUOCc62O2Mi/Xuib5b2sp4RRnmJJUdD9xWH3tJiNj6uOEcc72n8tgmL6hOzB7UgBnxf8AKtjRFf8fQgNiphsuwlBt4kQHeUV4XPLog2go5nLpoV55UPcDtql9r1HdDNQMW3tainbbPpkgPzbB8ovpXj8aL1WQHY13EwBXr8Vs1VuNtBBhWb0re0/XgTPy9elMWHiab9Rg3IyNnCktRBGof83oyNmTLmadMLaj8YEV1u0gGlCBHYSLb7KVL47J9K7OnBKnqid/DubWw4r0s0ADON7lhbnKLt0aw8lcbgQ6+W5HebtWlifu1D/fPq9N9wt1cmfeluFKXwzruSMNH4LWz9Ggn+ChXm3ih6Df0tyN1/pzvR9eHoKIE1nc084vymmPofQQd5kNFjOX7Qh5Xr9bIRtOs2ldAZOTb/5CrGYfbLvhfhgc1J46iiQeCIRvGiCh50bfqz1eMm/HB7GXp7OtNJ5XS3hXPdVYFo9dVBln+4cBtgt/1dizO391spHVL6U2udX4kaejKh8l9oDrRwgTZEd/AXOBru0=",id);
                    annotation { "Feature Name" : "Chamfer 18" }
                    chamfer(context, id + "F38Y7hO7iQAM14g_1", { "entities" : qUnion([EIhWieKiGZEIYJ_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1.5 * millimeter), 'expression' : "1.5 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.F38Y7hO7iQAM14g_1(id));
        features.FpnGFYXPmuOhmKw_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var RZcZRoayPLwdQi_query;
                    RZcZRoayPLwdQi_query=qCompressed(1.0,"&755$eJyVlduWqjgQhl8mc6nLcOYSEJQtAiaorTculKjYShAQdZ5+Atpqe9hrzR2mKvn/+qoS/9FFMDiQ7NyX8BzMtySJSGRldKdBo9UX2VpEsri8rnFsTUKXCORAFOfhbh6vDmER06QdFqEG+9xrJDinBEMeeMju2K7mzNqmb7pt0zUmWAU0i1dxEm7zq2QISFLExbnapYfAvP3AAjDbHZN5Wsd5QbPLogIMZGqB7bksQFOS1ZJ2pHPAjjSIIWxKwJoOWlQqT6LPHXKlN4PHOCNeytT3VfH1QRHAPTMwujPTDexgggnIv0mxWF8M2BFeAH2p7McUbYac7yLJUJgjSzNMpCAVhcZVTQWWP099L6Hn3OKTjTCDNDVPRXaICIpYeXhs+sGs3shVwBDPigg833O8zoR91uXHJNfEGvc1BwlI1ISKEJKQ/FuysQTWsdxHS+10Lksc/9FnLRQhgpZ4waofWLQ8S/OeMnTRnBYF3f0+BsHomt2ApMmDgqZ/SxDAliyLv2WIgPV0XbAwFKs4lkGc4yLMiuDBNJSBdVJNNUuEXYeuS9epXFcN1fwaTy1RD8UvCNxnCLqbDnfyXpnmXrRX7hBAIZzT0VJd9kSfURdvzu7bmZmeKw9HDOFhvBa8ftU2fCQkZYdA5XlHgyNNmfV6TumWhAlN9csHK0AAhudPXmzzT8S45c2dNsRWXg7+TbRvB/HwvUEFWM5pSm1+u/hWuoMxVxm04u2WFPVY6Q67Uz/cfo+N9CS9uCl/Z/5SnnTLsdXqfkxafQWd9hx15Xwdfkz60xrb4Ur+Knfd08ckbAV64YjHKX/YIQg/5p1GncnIpluMv1Z3FJxqVZMmszRu8cIXIoE8YLvkvWkclJoNno0LzwHGTQTYd+zg9bTPQ+Zsi07oxIvRd6s/zmfw5noo0ijs22auHI03DawH/izSL3u8saKe3s5a9eba46NOQxAeLarAdgMTYdMI7m+0nRS0Nsl0kCTfvENW+Pza8Cc60hs6l1FBInykHNwpI6j+n/sHe4PDdC9tzvGEToU7mmaDg8CX12rYVjV94/tPnZfFn9dDmLNcHrzDx9dX1MXmyTR80xpxbi0g8NciJOG5CEn6GZXXuHWPP3KRQrYkLl7LY886r0zktSfHA60PhVV1/Yx1uFuS7OH+Vf9Q/wFYYy9y",id);
                    var eSsgphTVwQxNik_query;
                    eSsgphTVwQxNik_query=qCompressed(1.0,"&50f$eJyFVNt2ojAU/ZnMoy7DnUfAoIwKmFBvL64oUbFIKKDV+foJaKvT1jVvcM7Z2Zcc+GWrYHxkxWWkkRVYpSyLWewW/GBBpzNSRS1mRXK61aSmBiUQJyU9rJLtkVYJz7q0ohYcSd870SVnBMogwF7P863hsotC5HeR78yJCXiRbJOMpuXtYApYViXVpUbZFKDPF6IA1O0hoWaXlBUvrkUDOBhZkRf4osFzVjSUXmxLwIstSCBsa8BdjDtcO53VUDqWxmAJ35OCBblgf6ttNwfFgAxQ5PSXyI+8aE4YKF9Ztd5dBXgxWQN7Y7xNOd6/SKFfa8Ua1rGBTUzxGseY4Y0YOk9684nHU0JmW6w5hpDtWg66zjk3SQZw8wu1jd8VPfI/vtlfQp67SZqyCsciAnsoAlrWuIZHqoPFMlawer2SO/PHia0NcIdp1aPDZD157Yym5RJ+anpReUxHHiqNd0dA4ResCdyLymfedO/GA7tbdGo16FwVx5g1csgUhVEj5wtxC7K2LvArzlNGM57b1weBMoHnRwgT5ET3pfKyijcOhAgsaR/GxC1GQRgMg95cPDb3n7DS0v5n/iH21yLc6PP+aep2+j9YbEGRT7jKwyDjl9KVs73S5COpjZhHDg3Lz2m2s6jXXeG+Xu7o06HfnalHt/rsdOifnw4RN7Krofq+kI8HDCGG8qdsooOkJBUtqkhAZE2kKdbcCp8sRI2+O27mr77+nZOeLw4cjI+LN21/SeZ8odwXpy2DUN+ZtGta9j4MK55/saOYt9GWLLcVkLJN9WP4Yt8Hvk/QGTkhcieS33BAeg0fS9IdpcDatKSIviL92Hfv/UffktBCVEDCoRd9tyl2XDbm+i7Qk7E1gsq23nFnRw8bVjx8cvUf5i96xomG",id);
                    var XWwQuhLoQeBfJR_query;
                    XWwQuhLoQeBfJR_query=qCompressed(1.0,"&4cd$eJx1VN16ojAQfZnsZf1MAMFLwKCsCjSh/t34RYkai8QCWn37DWira+tdmDmTc87MhD+OAV4PPD8PW3QBFinPEp54udzZ0G0ODRVLeC6O1xiqYxCBRBRstxDrAyuFzDqsZDYcop+Z+LznFGogJH7XD+zBvIMjHHRw4E5pG8hcrEXG0uJKxgDPSlGeqyqHAfz9QXWAO12s1GxEUcr8ErSAS7Ad+2GgEnLP85rSTxwE/MSGFMJGC3iz16ZsHU9GhA6F1Z/DT5HzcK/YPyrb9UUJoH0cu705DmI/nlIOindeLjcXAX5Cl+A9j1bmtHcce80eabmWUuTZLiYWaRPmXtnawIsW+yjM5LnwtGyrz6Hc41OZHxJOEmWPjnEUz6vCyi9BVdOIRnRiXDpAWsT8/8qXFfAGadllA7EcvTeH42IOSUI4WSlRb4ZM2NDHhfXpqlJoPNRCE3hnQ0788dZL+k4nb9bF0HrgeYFJw1TqF1KmnGVy71wOSnMb+EGMCcVufNsPPytlLVhxEqR9+VADicMoHITdqTrWoxS8sBWoXWPv7argg2Oy/Pa1nsTdzoL0zGLDnoL+Nsc+W5uT4653egqiXuyUA+Nzph12T0HOyvoYS7J9Q1HwFHQadacjX6aUTtbfvaYmEAUtWV7GCgxN1TC1lHb0ZMRE0+/GVOPVMH7g0PNVgP3Xw+yjtT2LqZzpt1VoaCAyN23WadvONopKuX8woqMr9AWtGjpI+ar8ZWMs4PWDgOITdiPsjVBQLbAn0pSX9f46A/V4v8ypgRLUvN2isaoJqCLSFr/mvVv+vg+opS43AI0GfvzTtnpUmjU1N6EpXu0h1NeVJnfDdiue34mq/g//AENDd8k=",id);
                    var CXxHPzMBhVWOis_query;
                    CXxHPzMBhVWOis_query=qCompressed(1.0,"&50f$eJx1VNt2qjAQ/ZmcR12GO4+AQakKmFBvL64oUbFIKKDV8/UnoK2etr7BzJ6ZvWc2/LFVMD6y4jLSyAqsUpbFLHYLfrCg0xmpIhazIjndYlITgxKIk5IeVsn2SKuEZ11aUQuOpJ+Z6JIzAmUQYK/n+dZw2UUh8rvId+bEBLxItklG0/LWmAKWVUl1qatsCtDXC1EA6vaQYLNLyooX16ABHIysyAt8keA5K5qRXmxLwIstSCBsa8BdjDtcO53VUDqWxmAJP5KCBbmY/l7LbhrFgAxQ5PSXyI+8aE4YKN9Ytd5dCXgxWYO3Itzo8/5p6nb6NVesYR0b2MQUr3GMGd4I0HnSm088nhIy22LNMQRt13LQFefcKBnAzS/UNl4qeuR/fbO/hDx3kzRlFY7FCuyhWNCyrmvmSPVisYwVrF5Pcp/82bG1Ae4wrXp0mKwnb53RtFzCL06vKo/pyEOl8eGIUvit1gTuReUzb7p344HdLTo1G3SuimPMGjpkisKoofNtcAuyti7qV5ynjGY8t68PosoEnh8hTJAT3U3lZRVvFAgSWNI+hYkrRkEYDIPeXDw2909YaWk/xWMIfxHQgkJ9uMrDIOOX0pWzvdKol9Rm1GMHUQyf3m47i3rdFe7r5Y4+Bb10ph7d6rPToX9+CiJuZFdD9WMhHw9PQfbGeJ9yvH+VQh9D+UsY0UFSkooWVSTwsiK2KWxuhU8MgeX4YScN/qr8f5z03DhwMD4u3rX9JZnzhXI3TlsGob4zade07H0YVjz/pkUxb9CWLLcVkLJN9et5hN8Hvk/QGTkhcieS38yA9HoeLEn3KgXWoqVahCL9mnfv+UfdkuBCVEDCoRf9lCk8LhtzfRfoydgaQWVbe9zZ0cOGFQ+fXP2H+QdFnom1",id);
                    var hFIoUVwdgZGadc_query;
                    hFIoUVwdgZGadc_query=qCompressed(1.0,"&4f2$eJyFVMmWojAU/Zn0sjwmyOASMCitAiaU08YTJSgWEgtw+vsOaJXW4OkdedO99+WGP5YKRgeeX4YaXYJlyrOIR04udia0m0NVxiKeJ8dbDNUxiECUFGy3TNYHViYi67CSmXCIfmbCy55TqACfuF3XMweLDg6w18GePaNtIPJknWQsLW5gDPCsTMpL1WUxgD8PtAVwp4slm01SlCK/Bg1gE2yGru/JhNjzvIZ0IwsBNzIhhbChAWc+agrteFYDdCiM/gKekpz7e4n+XsmuB0WA9nFo9xbYC91wRjko3ni52lwJuBFdgfO4Oxu7IqV0uiaabUhGjmljYpA2YfYNrQ2cYLkP/ExcCkfJtq0FFHt8LvNDxEkk5dEJDsJF1VjpJahaGlFIi6jXDRCN6F9HvsTAGaRllw2S1fitOZwUC0giwkksSb2qImJDFxfGyZatUP3WC3XgXFQxdSdbJ+pbnbxZN0PjG84LjBq6ZL8UIuUsE3vr+iE5t4HrhZhQbId3f7hZKWrCEpMg5UOHvJDQD/yB353Jz/oqE16Y2v+0ktWnorc8iPVZ7zhxmr0HRQTqNe8a8nGSPPGnw9bTsNtZkp5ebNjTor/NicvW+vS4652fFlEntMqBeporh93TIis23ieCbF9R4BEIP+lTHSQFLVlehjcllXPN4IkPiMJ+V/61Dj33C+yPDvN3bXtJZmLeuvuloYBA37RZp21a2yAoxf6blpZ2K31BcaMFUh6Xv9jKAE7f8yg+YzvAzhh5lcudJE15WZvcGsgX/iFOXhBBzfsUhVdLQEgCKfGveeeef9wDktyoCmgwcMOfsuXLU4yZvvH1ZGQOYWtdcbI3bBfz/IFU9RP5By/ggdg=",id);
                    annotation { "Feature Name" : "Chamfer 19" }
                    chamfer(context, id + "FpnGFYXPmuOhmKw_1", { "entities" : qUnion([RZcZRoayPLwdQi_query, eSsgphTVwQxNik_query, XWwQuhLoQeBfJR_query, CXxHPzMBhVWOis_query, hFIoUVwdgZGadc_query]), "chamferMethod" : ChamferMethod.FACE_OFFSET, "chamferType" : ChamferType.EQUAL_OFFSETS, "width" : { 'value' : try(1 * millimeter), 'expression' : "1 mm" }.value, "width1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "oppositeDirection" : false, "width2" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "angle" : { 'value' : try(45 * degree), 'expression' : "45 deg" }.value, "directionOverrides" : qUnion([]), "tangentPropagation" : true, "asVersion" : FeatureScriptVersionNumber.V2695_SIMULATION_ERROR_STRING_CHANGES });
                }
            };
        try(features.FpnGFYXPmuOhmKw_1(id));
        features.F79Cfw3Cqbezg2c_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessF79Cfw3Cqbezg2c_1 = { "9QeAdxl2i44v" : [0.00622277008369565, 0.0012500000000000013, 1.0, 0.0, -0.0014427700836956488, 0.002057229916304351], "tOmuGDxO11pB" : [0.010280000000000001, 0.0011559985097497716, 1.2246467991473532E-16, -1.0, 0.00190599850974977, 0.00790599850974977], "QEzcA507I4j8.0.visualSharp" : [0.010280000000000001, 0.0012500000000000013], "QEzcA507I4j8.0.filletArc" : [0.008280000000000001, -7.499999999999987E-4, 1.0, 0.0, 0.002, -1.0, 1.0842021724855044E-16, 1.5707963267948966], "QEzcA507I4j8.0.tangentA" : [1.0842021724855044E-16], "QEzcA507I4j8.0.tangentB" : [1.5707963267948966] };
                    {
                    }
                    var ulGqgPSYTuncRR_query;
                    ulGqgPSYTuncRR_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S5.7$RightplaneOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 15" }
                    var sketch = newSketch(context, id + "F79Cfw3Cqbezg2c_1", { "sketchPlane" : qUnion([ulGqgPSYTuncRR_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                    skLineSegment(sketch, "9QeAdxl2i44v", { "construction" : false, "index" : "1" });
                    skLineSegment(sketch, "tOmuGDxO11pB", { "construction" : false, "index" : "2" });
                    skPoint(sketch, "QEzcA507I4j8.0.visualSharp", { "construction" : false, "index" : "1" });
                    skArc(sketch, "QEzcA507I4j8.0.filletArc", { "construction" : false, "index" : "1" });
                    {
                        skConstraint(sketch, "9QeAdxl2i44v.endSnap0", { "constraintType" : ConstraintType.HORIZONTAL, "index" : "1", "name" : "", "localFirst" : "9QeAdxl2i44v" });
                    }
                    {
                        skConstraint(sketch, "tOmuGDxO11pB.endSnap0", { "constraintType" : ConstraintType.VERTICAL, "index" : "1", "name" : "", "localFirst" : "tOmuGDxO11pB" });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.visualSharp.coincidentB", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "QEzcA507I4j8.0.visualSharp", "localSecond" : "9QeAdxl2i44v", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.visualSharp.coincident", { "constraintType" : ConstraintType.COINCIDENT, "index" : "2", "name" : "", "localFirst" : "QEzcA507I4j8.0.visualSharp", "localSecond" : "tOmuGDxO11pB", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.filletArc.startSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "3", "name" : "", "localFirst" : "QEzcA507I4j8.0.filletArc.start", "localSecond" : "tOmuGDxO11pB.start", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.filletArc.endSnap", { "constraintType" : ConstraintType.COINCIDENT, "index" : "4", "name" : "", "localFirst" : "QEzcA507I4j8.0.filletArc.end", "localSecond" : "9QeAdxl2i44v.end", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.tangentA", { "constraintType" : ConstraintType.TANGENT, "index" : "1", "name" : "", "localFirst" : "tOmuGDxO11pB", "localSecond" : "QEzcA507I4j8.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.tangentB", { "constraintType" : ConstraintType.TANGENT, "index" : "2", "name" : "", "localFirst" : "9QeAdxl2i44v", "localSecond" : "QEzcA507I4j8.0.filletArc", "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        skConstraint(sketch, "QEzcA507I4j8.0.radius", { "constraintType" : ConstraintType.RADIUS, "index" : "1", "name" : "", "localFirst" : "QEzcA507I4j8.0.filletArc", "length" : { 'value' : try(2 * millimeter), 'expression' : "2 mm" }.value, "radiusDisplay" : RadiusDisplay.RADIAL, "labelRatio" : 0.002999999999999973, "labelAngle" : 0.7853981633973972 * radian, "sketchToolType" : SketchToolType.FILLET });
                    }
                    {
                        var cWmmZuNAtklrRs_query;
                        cWmmZuNAtklrRs_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FCXHSFFoqb9uMdz_1planeOpS9$queryTypeS5$DUMMY",id);
                        skConstraint(sketch, "GrMqb6IVRUGW", { "constraintType" : ConstraintType.DISTANCE, "index" : "1", "name" : "", "externalFirst" : qUnion([cWmmZuNAtklrRs_query]), "localSecond" : "9QeAdxl2i44v", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(-1.3 * millimeter), 'expression' : "-1.3 mm" }.value, "halfSpace0" : DimensionHalfSpace.RIGHT, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : -0.8713220724450867, "labelDistance" : -9.771314756498199E-4 * meter });
                    }
                    {
                        var ZDGmqafHikCAzH_query;
                        ZDGmqafHikCAzH_query=qCompressed(1.0,"&305$eJx1Utt2ojAU/ZnM6yyDcvERMAhWkSYZL31hBUmRFglCsNKvn4DOtLNm+Zhkn307+eHo4LnldbcySAKSgpcpT71anGzojlY6gRpI84adkjxrmcxFOWOS2XCl/f9Cu4oTOAZrHMyD0F7GMxShcIZCd0+mQNR5lpesaGxtIGaAlzKXXT/lMID+HsgEoNkcKTfHvJGivl1awMXIpsE6VA+i4vUgGaSOBoLUhgTCnwbwXp5Hwrhc9UhrG+sphh95zdeVUj/3EQeiFJAnRF0/RiEN6J5w0LxzeTjeDAQpOYDFaBuwzNxdTv6194p1bGATW3iKE3zAKeYK1GSflK5ZcV5Uuy+Ae7h5mQIvSqpoXYqu8cbl2ySGokJXWbcpxwcVnmxRRON70HvtQSnF0I6BYV8x1vAYT2zjoYf3Ono19/5l6438h6BsR+ezBPtmc2QYjh7iiEcdudQ/Xsbt6SHIebXOW4HffmlR+BB03cz3m0AUhOwyrLum2qhnu6jHERPkDZGsllSNQFN1oTZrR3EPGAi/J4fKr1LQpneJAf+nu4GyZzfABmGKdv9uwAJe1THHWkjWis9w6vcb8PKi4FKRqCRL9Tfj2+RvCWPzqA==",id);
                        skConstraint(sketch, "S04wqkxHuOgt", { "constraintType" : ConstraintType.DISTANCE, "index" : "2", "name" : "", "externalFirst" : qUnion([ZDGmqafHikCAzH_query]), "localSecond" : "tOmuGDxO11pB", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "halfSpace1" : DimensionHalfSpace.RIGHT, "labelRatio" : 0.5703308828626938, "labelDistance" : 2.555037847624432E-5 * meter });
                    }
                    {
                        skConstraint(sketch, "WgV1ssD565os", { "constraintType" : ConstraintType.LENGTH, "index" : "1", "name" : "", "localFirst" : "9QeAdxl2i44v", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(3.5 * millimeter), 'expression' : "3.5 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.8788003289139307, "labelDistance" : -0.007177538749544949 * meter });
                    }
                    {
                        skConstraint(sketch, "VWlVzjjvHvKU", { "constraintType" : ConstraintType.LENGTH, "index" : "2", "name" : "", "localFirst" : "tOmuGDxO11pB", "direction" : DimensionDirection.MINIMUM, "length" : { 'value' : try(6 * millimeter), 'expression' : "6 mm" }.value, "alignment" : DimensionAlignment.ALIGNED, "labelRatio" : 0.5133960955466885, "labelDistance" : -0.002614932685357802 * meter });
                    }
                    skSetInitialGuess(sketch, initialGuessF79Cfw3Cqbezg2c_1);
                    skSolve(sketch);
                }
            };
        try(features.F79Cfw3Cqbezg2c_1(id));
        features.FQxgb3Fa7qDDQXk_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var alAtXiZFViZdKV_query;
                    alAtXiZFViZdKV_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F79Cfw3Cqbezg2c_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$tOmuGDxO11pB",id);
                    var JsIKVODIFDcdku_query;
                    JsIKVODIFDcdku_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F79Cfw3Cqbezg2c_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$tOmuGDxO11pBend",id);
                    annotation { "Feature Name" : "Plane 1" }
                    cPlane(context, id + "FQxgb3Fa7qDDQXk_1", { "entities" : qUnion([alAtXiZFViZdKV_query, JsIKVODIFDcdku_query]), "cplaneType" : CPlaneType.LINE_POINT, "offset" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "angle" : { 'value' : try(0 * degree), 'expression' : "0 deg" }.value, "oppositeDirection" : false, "flipAlignment" : false, "flipNormal" : false, "width" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "height" : { 'value' : try(150 * millimeter), 'expression' : "150 mm" }.value, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FQxgb3Fa7qDDQXk_1(id));
        features.FwdX5cbG1TYSob9_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    const initialGuessFwdX5cbG1TYSob9_1 = { "r6DpdMgYEPrN" : [0.0, -0.010680000000000002, 1.0, 0.0, 0.0015, -1.0] };
                    {
                    }
                    var cwUvinnocLabOH_query;
                    cwUvinnocLabOH_query=qCompressed(1.0,"%B5$QueryM4Sa$entityTypeBa$EntityTypeS4$FACESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.7$FQxgb3Fa7qDDQXk_1planeOpS9$queryTypeS5$DUMMY",id);
                    annotation { "Feature Name" : "Sketch 16" }
                    var sketch = newSketch(context, id + "FwdX5cbG1TYSob9_1", { "sketchPlane" : qUnion([cwUvinnocLabOH_query]), "disableImprinting" : false, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                    skCircle(sketch, "r6DpdMgYEPrN", { "construction" : false, "index" : "1" });
                    {
                        var JAxfmDckUhuiXw_query;
                        JAxfmDckUhuiXw_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS6$VERTEXSb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F79Cfw3Cqbezg2c_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.3$tOmuGDxO11pBend",id);
                        skConstraint(sketch, "r6DpdMgYEPrN.centerSnap0", { "constraintType" : ConstraintType.COINCIDENT, "index" : "1", "name" : "", "localFirst" : "r6DpdMgYEPrN.center", "externalSecond" : qUnion([JAxfmDckUhuiXw_query]) });
                    }
                    {
                        skConstraint(sketch, "8dG1SgShWWIK", { "constraintType" : ConstraintType.DIAMETER, "index" : "1", "name" : "", "localFirst" : "r6DpdMgYEPrN", "length" : { 'value' : try(3 * millimeter), 'expression' : "3 mm" }.value, "labelRatio" : 2.254802808467895, "labelAngle" : -0.514704077075048 * radian });
                    }
                    skSetInitialGuess(sketch, initialGuessFwdX5cbG1TYSob9_1);
                    skSolve(sketch);
                }
            };
        try(features.FwdX5cbG1TYSob9_1(id));
        features.FAfYXYvyDc25rWo_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var LfWQOGXIEMcuDt_query;
                    LfWQOGXIEMcuDt_query = qSketchRegion(id + "FwdX5cbG1TYSob9_1", true);
                    var crShnxFNkneUzv_query;
                    crShnxFNkneUzv_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F79Cfw3Cqbezg2c_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$tOmuGDxO11pB",id);
                    var BVaMKvbLQvRFow_query;
                    BVaMKvbLQvRFow_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F79Cfw3Cqbezg2c_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1.9$QEzcA507I4j80filletArc",id);
                    var VNPbqzKDnkASAo_query;
                    VNPbqzKDnkASAo_query=qCompressed(1.0,"%B5$QueryM5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$F79Cfw3Cqbezg2c_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc$9QeAdxl2i44v",id);
                    var eIqISlwoOSnwxo_query;
                    eIqISlwoOSnwxo_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Sweep 2" }
                    sweep(context, id + "FAfYXYvyDc25rWo_1", { "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.ADD, "surfaceOperationType" : NewSurfaceOperationType.NEW, "profiles" : qUnion([LfWQOGXIEMcuDt_query]), "surfaceProfiles" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "path" : qUnion([crShnxFNkneUzv_query, BVaMKvbLQvRFow_query, VNPbqzKDnkASAo_query]), "profileControl" : ProfileControlMode.NONE, "lockFaces" : qUnion([]), "lockDirectionQuery" : qUnion([]), "trimEnds" : true, "defaultScope" : false, "booleanScope" : qUnion([eIqISlwoOSnwxo_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS, "extendToFullPath" : true });
                }
            };
        try(features.FAfYXYvyDc25rWo_1(id));
        features.FALj0i7RNAask5p_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var SMtNWDoEOamCCw_query;
                    SMtNWDoEOamCCw_query=qCompressed(1.0,"&362$eJyFUU2TojAQ/TPZo5YJX3JECC61CkzCzMqJCiTjpEYFA+q4v34DzK5VevCQqk6/fq/7df9YWODlJNR1bdMScKHkWfBQ1Xt/pjMQAS5bti/l9sQ6WR8C1jEPrtEjkl0bQaEBEhIto9hbFQFOcRzg2M+pC2olt/LAdq2HtLBFGRCHTnbXnrVgAP//UBu8YZLhjZ7mQ7Zdrcb0HPgEe1mUxBqoG6GGphFfIBBxD1IIpzYIHdd/vxj+sRR/tqgq4EUqkTS6/7G3OAhxQH/hzP9Z4DiLspwK0H6KrvoYR4g4raYWcF+Ex792SJrmue2Y6vqhieU71AQ4WGLikDlx/WpsPBEgvPCNVZVLqBXr0i0gqQgnglZA2UHD19scpyr+Vgg9f1CgDpAt7eXDm5ij4fd8k5+vQYUs9bsuYN3QixANqfoteGkx8GF/BoJ0KkvSZJUscx0OS5Wi9eAw8Kw/4r9KYhDTs0cjBMJHC7EKDjPFXl9rM94fbxamEJR8y5XJorW9DGZ3EgSh78oJMnUtfIKjJ7j1BL+3cI87PeYOGGTZzaILwuTLNmg5J5/s7VJd+sXir06duNACkN94I2di6GtoWlnXO8EOdbMYA30HE/hJmj8QYDWdGKZ+FtBFFqDpKsr+AlMjBi4=",id);
                    var GoUSFMnLWmSVNl_query;
                    GoUSFMnLWmSVNl_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD5R5C7S4$FACER7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var uHwUaBGdVKDsSc_query;
                    uHwUaBGdVKDsSc_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 7" }
                    extrude(context, id + "FALj0i7RNAask5p_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([SMtNWDoEOamCCw_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([GoUSFMnLWmSVNl_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([uHwUaBGdVKDsSc_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2909_REVERT_RULED_SURFACE_PROJECTED_EDGES });
                }
            };
        try(features.FALj0i7RNAask5p_1(id));
        return context;
        features.Fr7DsBANFJBJag3_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var cIkzNnSrbYtEwZ_query;
                    cIkzNnSrbYtEwZ_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Transform 2" }
                    transform(context, id + "Fr7DsBANFJBJag3_1", { "entities" : qUnion([cIkzNnSrbYtEwZ_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dz" : { 'value' : try(0.5 * millimeter), 'expression' : "0.5 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : false, "asVersion" : FeatureScriptVersionNumber.V2473_SM_DERIVED_ERROR_CASE });
                }
            };
        try(features.Fr7DsBANFJBJag3_1(id));
        features.FJRubhM1Y0eIW2J_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (false)
                {
                    {
                    }
                    var cTuPkQrSaFtJgE_query;
                    cTuPkQrSaFtJgE_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Transform 3" }
                    transform(context, id + "FJRubhM1Y0eIW2J_1", { "entities" : qUnion([cTuPkQrSaFtJgE_query]), "transformType" : TransformType.TRANSLATION_3D, "oppositeDirectionEntity" : false, "transformLine" : qUnion([]), "transformAxis" : qUnion([]), "transformDirection" : qUnion([]), "distance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "uniform" : true, "scale" : { 'value' : try(1), 'expression' : "1" }.value, "scaleX" : { 'value' : try(1), 'expression' : "1" }.value, "scaleY" : { 'value' : try(1), 'expression' : "1" }.value, "scaleZ" : { 'value' : try(1), 'expression' : "1" }.value, "baseConnector" : qUnion([]), "destinationConnector" : qUnion([]), "oppositeDirectionMateAxis" : false, "secondaryAxisType" : MateConnectorAxisType.PLUS_X, "angle" : { 'value' : try(30 * degree), 'expression' : "30 deg" }.value, "oppositeDirection" : false, "dx" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "dy" : { 'value' : try(19 * millimeter), 'expression' : "19 mm" }.value, "dz" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "scalePoint" : qUnion([]), "makeCopy" : true, "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FJRubhM1Y0eIW2J_1(id));
        features.FT9JCk1t4wTFrWi_1 = function(id)
            {
                annotation { 'unused' : true }
                var features = features;
                if (true)
                {
                    {
                    }
                    var EPCKsjDfRaKrpB_query;
                    EPCKsjDfRaKrpB_query=qCompressed(1.0,"&362$eJyFUU2TojAQ/TPZo5YJX3JECC61CkzCzMqJCiTjpEYFA+q4v34DzK5VevCQqk6/fq/7df9YWODlJNR1bdMScKHkWfBQ1Xt/pjMQAS5bti/l9sQ6WR8C1jEPrtEjkl0bQaEBEhIto9hbFQFOcRzg2M+pC2olt/LAdq2HtLBFGRCHTnbXnrVgAP//UBu8YZLhjZ7mQ7Zdrcb0HPgEe1mUxBqoG6GGphFfIBBxD1IIpzYIHdd/vxj+sRR/tqgq4EUqkTS6/7G3OAhxQH/hzP9Z4DiLspwK0H6KrvoYR4g4raYWcF+Ex792SJrmue2Y6vqhieU71AQ4WGLikDlx/WpsPBEgvPCNVZVLqBXr0i0gqQgnglZA2UHD19scpyr+Vgg9f1CgDpAt7eXDm5ij4fd8k5+vQYUs9bsuYN3QixANqfoteGkx8GF/BoJ0KkvSZJUscx0OS5Wi9eAw8Kw/4r9KYhDTs0cjBMJHC7EKDjPFXl9rM94fbxamEJR8y5XJorW9DGZ3EgSh78oJMnUtfIKjJ7j1BL+3cI87PeYOGGTZzaILwuTLNmg5J5/s7VJd+sXir06duNACkN94I2di6GtoWlnXO8EOdbMYA30HE/hJmj8QYDWdGKZ+FtBFFqDpKsr+AlMjBi4=",id);
                    var UBWZDeiAtDryii_query;
                    UBWZDeiAtDryii_query=qCompressed(1.0,"%B5$QueryM5Sb$derivedFromC0M5S12$disambiguationDataA1M2S12$disambiguationTypeS13$ORIGINAL_DEPENDENCYS9$originalsA1C0M5Sa$entityTypeBa$EntityTypeS4$EDGESb$historyTypeS8$CREATIONSb$operationIdB2$IdA1S11.6$FNrDn0raUUo4Nmq_1wireOpS9$queryTypeSd$SKETCH_ENTITYSe$sketchEntityIdSc.1$bdgdr4aIM6GD5R5C7S4$FACER7R8R9CcA1S11.9$FOx63Sb8RkaVwcw_1opExtrudeRcSa$SWEPT_FACER5R14R7R8R9CcA1S-17.7.9$booleanopBooleanRcS4$COPY",id);
                    var xAXoXpHcOBGaaI_query;
                    xAXoXpHcOBGaaI_query=qCompressed(1.0,"&507$eJyFU113ojAQ/TPZR3tI+BAeAYOlVWATtHVfOEjSkrMqCFHrv98A7dZ2bfcBTsjMnbn3zvDDM8HPA2/Oc4uuAeONOHIWNNXW1+YmhQgw0ebbtXg+5FJUu0kucxfO0b+R9FxzCnUQk3AaRu4sm+AERxMc+SvqgKoRz2KXb1rX6AvngO+kkOcO5eUA//2gBsCTKVZcStHKqhkubeAT7KZhHKlAVfOmbxkyD4GQuZBCeGOB4HTcsyf35Xw8UnHnZdpJNDyuVfd9J7AvxAC9x6l/m+EoDdMV5aD9zWVRDgRCRgtV6GdQHc/W+t5eRGRdSTmYQUxikTGxiUPWpCCMcDqC+o0OZFV/EzfAhj/JbxJMoLwpJTH9sRLvxZPVkOQXgzAHBC8OdpqdsZ1W5TGaZVpV4xfZHBgnhXKSPuAkzXog7GZDkPIrjZN4Fk9X6tg7LXjrWoqFRSCBzmuzwPVx14yOgWipzBsZKHKwUGWV426SdQk9da1/v5YnOjFc9FHSG9sRB4EX1YvteG//amO2tzPtVWwBfLh7KlDrrA6bhEBNoRH8CB+D4D4aL5ZqioeH0ojnGaxqeuK8vpDa0/6EHSHnZqy8WlfVhue7qvaGg4IZwI+T1VcyCLIJRBflCGKKMOKXVzpUVzq6ih58UH5aYIlJih+vzHgEczXntnP4imgbBNrjKdF3gln8tJjddaIDsdlw2av2ZupHep/FdQJEd75orKsNYJdqjG4iBhy24aKY8fVIHc06E8t3VtuytG8z+DZS1cAAk83Ws4tGUj8vPy26kb+R0btcC3wft/8Tz8G7DoTSC45QkUTLyDwJLTqZy4fbqCeJdAWA+eWiGCobMfVwoNw1AU1mYfoHMSR94A==",id);
                    annotation { "Feature Name" : "Extrude 8" }
                    extrude(context, id + "FT9JCk1t4wTFrWi_1", { "domain" : OperationDomain.MODEL, "bodyType" : ExtendedToolBodyType.SOLID, "operationType" : NewBodyOperationType.REMOVE, "surfaceOperationType" : NewSurfaceOperationType.NEW, "flatOperationType" : FlatOperationType.REMOVE, "entities" : qUnion([EPCKsjDfRaKrpB_query]), "surfaceEntities" : qUnion([]), "wallShape" : qUnion([]), "midplane" : false, "thickness1" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "flipWall" : false, "thickness2" : { 'value' : try(0 * millimeter), 'expression' : "0 mm" }.value, "thickness" : { 'value' : try(5 * millimeter), 'expression' : "5 mm" }.value, "endBound" : BoundingType.UP_TO_SURFACE, "oppositeDirection" : true, "depth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "endBoundEntityFace" : qUnion([UBWZDeiAtDryii_query]), "endBoundEntityBody" : qUnion([]), "endBoundEntityVertex" : qUnion([]), "hasOffset" : false, "offsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "offsetOppositeDirection" : false, "hasExtrudeDirection" : false, "extrudeDirection" : qUnion([]), "startOffset" : false, "startOffsetBound" : StartOffsetType.BLIND, "startOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "startOffsetOppositeDirection" : false, "startOffsetEntity" : qUnion([]), "symmetric" : false, "hasDraft" : false, "draftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "draftPullDirection" : false, "hasSecondDirection" : false, "secondDirectionBound" : BoundingType.BLIND, "secondDirectionOppositeDirection" : true, "secondDirectionDepth" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionBoundEntityFace" : qUnion([]), "secondDirectionBoundEntityBody" : qUnion([]), "secondDirectionBoundEntityVertex" : qUnion([]), "hasSecondDirectionOffset" : false, "secondDirectionOffsetDistance" : { 'value' : try(25 * millimeter), 'expression' : "25 mm" }.value, "secondDirectionOffsetOppositeDirection" : false, "hasSecondDirectionDraft" : false, "secondDirectionDraftAngle" : { 'value' : try(3 * degree), 'expression' : "3 deg" }.value, "secondDirectionDraftPullDirection" : false, "defaultScope" : false, "booleanScope" : qUnion([xAXoXpHcOBGaaI_query]), "defaultSurfaceScope" : true, "booleanSurfaceScope" : qUnion([]), "asVersion" : FeatureScriptVersionNumber.V2837_REVERT_ASM_MIRROR_SUPPORT_FLAT_PARTS });
                }
            };
        try(features.FT9JCk1t4wTFrWi_1(id));
    }, millimeter, {});
