#!/usr/bin/env python3
"""
Generate BEAST2 XML files from validated DNA FASTA alignments.
Configured for BEAST 2.7.7 with HKY + Gamma(4) and Strict Clock.
"""
import os
import argparse
from Bio import SeqIO

# Corrected Namespace for BEAST 2.7.7
NAMESPACE = (
    "beast.base.core:beast.base.evolution.alignment:"
    "beast.base.evolution.tree:beast.base.evolution.tree.coalescent:"
    "beast.base.evolution.speciation:beast.base.evolution.likelihood:"
    "beast.base.evolution.substitutionmodel:beast.base.evolution.sitemodel:"
    "beast.base.evolution.branchratemodel:beast.base.evolution.operator:"
    "beast.base.inference:beast.base.inference.operator:"
    "beast.base.inference.distribution:beast.base.inference.util"
)

def generate_xml(gene_name, records, output_dir):
    fid = gene_name.replace(" ", "_").replace("-", "_")
    
    # Build sequences block
    seqs = "\n".join([
        f'        <sequence id="seq_{rec.id}" taxon="{rec.id}" value="{str(rec.seq).upper()}"/>'
        for rec in records
    ])
    taxa = "\n".join([f'        <taxon id="{rec.id}" spec="Taxon"/>' for rec in records])

    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<beast version="2.7" namespace="{NAMESPACE}">
    <data id="alignment_{fid}" name="alignment_{fid}" dataType="nucleotide">
{seqs}
    </data>

    <taxonset id="taxa_{fid}" spec="TaxonSet">
{taxa}
    </taxonset>

    <tree id="tree_{fid}" spec="beast.base.evolution.tree.Tree" estimate="true">
        <taxonset idref="taxa_{fid}"/>
    </tree>

    <init id="randomTree_{fid}" spec="beast.base.evolution.tree.coalescent.RandomTree" estimate="false">
        <taxonset idref="taxa_{fid}"/>
        <populationModel id="initPopModel_{fid}" spec="ConstantPopulation">
            <popSize id="initPopSize_{fid}" spec="parameter.RealParameter" value="1.0"/>
        </populationModel>
    </init>

    <siteModel id="siteModel_{fid}" spec="SiteModel" gammaCategoryCount="4">
        <mutationRate id="mutationRate_{fid}" spec="parameter.RealParameter" value="1.0" estimate="false"/>
        <shape id="shape_{fid}" spec="parameter.RealParameter" value="1.0" lower="0.0"/>
        <substModel id="substModel_{fid}" spec="HKY">
            <frequencies id="freqs_{fid}" spec="Frequencies" data="@alignment_{fid}"/>
            <kappa id="kappa_{fid}" spec="parameter.RealParameter" value="2.0" lower="0.0"/>
        </substModel>
    </siteModel>

    <branchRateModel id="clockModel_{fid}" spec="beast.base.evolution.branchratemodel.StrictClockModel">
        <clock.rate id="clockRate_{fid}" spec="parameter.RealParameter" value="0.01" lower="0.0"/>
    </branchRateModel>

    <distribution id="treePrior_{fid}" spec="beast.base.evolution.speciation.YuleModel">
        <birthDiffRate id="birthDiffRate_{fid}" spec="parameter.RealParameter" value="1.0" lower="0.0"/>
        <tree idref="tree_{fid}"/>
    </distribution>

    <distribution id="calibrationPrior_{fid}" spec="CompoundDistribution">
        <distribution id="clockRatePrior_{fid}" spec="beast.base.inference.distribution.Prior" x="@clockRate_{fid}">
            <distr id="clockRateDistr_{fid}" spec="beast.base.inference.distribution.LogNormalDistributionModel">
                <M id="meanClockRate_{fid}" spec="parameter.RealParameter" value="-4.605170185988091"/>
                <S id="stdevClockRate_{fid}" spec="parameter.RealParameter" value="1.25"/>
                <meanInRealSpace>true</meanInRealSpace>
            </distr>
        </distribution>
        <distribution id="yuleBirthPrior_{fid}" spec="beast.base.inference.distribution.Prior" x="@birthDiffRate_{fid}">
            <distr id="yuleBirthDistr_{fid}" spec="beast.base.inference.distribution.Exponential">
                <mean id="yuleBirthMean_{fid}" spec="parameter.RealParameter" value="10.0"/>
            </distr>
        </distribution>
        <distribution id="gammaShapePrior_{fid}" spec="beast.base.inference.distribution.Prior" x="@shape_{fid}">
            <distr id="gammaShapeDistr_{fid}" spec="beast.base.inference.distribution.Exponential">
                <mean id="gammaShapeMean_{fid}" spec="parameter.RealParameter" value="1.0"/>
            </distr>
        </distribution>
    </distribution>

    <distribution id="treeLikelihood_{fid}" spec="ThreadedTreeLikelihood" threads="4">
        <data idref="alignment_{fid}"/>
        <tree idref="tree_{fid}"/>
        <siteModel idref="siteModel_{fid}"/>
        <branchRateModel idref="clockModel_{fid}"/>
    </distribution>

    <distribution id="posterior_{fid}" spec="CompoundDistribution">
        <distribution id="prior_{fid}" spec="CompoundDistribution">
            <distribution idref="treePrior_{fid}"/>
            <distribution idref="calibrationPrior_{fid}"/>
        </distribution>
        <distribution id="likelihood_{fid}" spec="CompoundDistribution">
            <distribution idref="treeLikelihood_{fid}"/>
        </distribution>
    </distribution>

    <run id="mcmc_{fid}" spec="MCMC" chainLength="100000000" storeEvery="10000">
        <state id="state_{fid}" spec="State" storeEvery="10000">
            <stateNode idref="tree_{fid}"/>
            <stateNode idref="birthDiffRate_{fid}"/>
            <stateNode idref="clockRate_{fid}"/>
            <stateNode idref="shape_{fid}"/>
            <stateNode idref="kappa_{fid}"/>
        </state>
        <distribution idref="posterior_{fid}"/>

        <operator id="TreeScaler_{fid}" spec="ScaleOperator" scaleFactor="0.75" weight="3.0" tree="@tree_{fid}"/>
        <operator id="TreeRootScaler_{fid}" spec="ScaleOperator" scaleFactor="0.75" weight="3.0" tree="@tree_{fid}" rootOnly="true"/>
        <operator id="UniformOperator_{fid}" spec="Uniform" weight="30.0" tree="@tree_{fid}"/>
        <operator id="SubtreeSlide_{fid}" spec="SubtreeSlide" weight="15.0" tree="@tree_{fid}"/>
        <operator id="Narrow_{fid}" spec="Exchange" isNarrow="true" weight="15.0" tree="@tree_{fid}"/>
        <operator id="Wide_{fid}" spec="Exchange" isNarrow="false" weight="3.0" tree="@tree_{fid}"/>
        <operator id="WilsonBalding_{fid}" spec="WilsonBalding" weight="3.0" tree="@tree_{fid}"/>
        <operator id="BirthDiffRateScaler_{fid}" spec="ScaleOperator" scaleFactor="0.75" weight="3.0" parameter="@birthDiffRate_{fid}"/>
        <operator id="ClockRateScaler_{fid}" spec="ScaleOperator" scaleFactor="0.75" weight="3.0" parameter="@clockRate_{fid}"/>
        <operator id="ShapeScaler_{fid}" spec="ScaleOperator" scaleFactor="0.75" weight="3.0" parameter="@shape_{fid}"/>
        <operator id="KappaScaler_{fid}" spec="ScaleOperator" scaleFactor="0.75" weight="3.0" parameter="@kappa_{fid}"/>

        <logger id="tracelog_{fid}" spec="Logger" fileName="{fid}.log" logEvery="10000" sanitiseHeaders="true" sort="smart">
            <log idref="posterior_{fid}"/><log idref="prior_{fid}"/><log idref="likelihood_{fid}"/>
            <log idref="treeLikelihood_{fid}"/><log idref="treePrior_{fid}"/>
            <log idref="birthDiffRate_{fid}"/><log idref="clockRate_{fid}"/>
            <log idref="shape_{fid}"/><log idref="kappa_{fid}"/>
            <log id="TreeHeight_{fid}" spec="beast.base.evolution.tree.TreeStatLogger" tree="@tree_{fid}"/>
        </logger>
        <logger id="screenlog_{fid}" spec="Logger" logEvery="1000000">
            <log idref="posterior_{fid}"/>
            <log id="ESS.likelihood" spec="beast.base.inference.util.ESS" arg="@likelihood_{fid}"/>
        </logger>
        <logger id="treelog_{fid}" spec="Logger" fileName="{fid}.trees" logEvery="10000" mode="tree">
            <log id="TreeWithMetaDataLogger_{fid}" spec="beast.base.evolution.TreeWithMetaDataLogger" tree="@tree_{fid}"/>
        </logger>
        <operatorschedule id="OperatorSchedule_{fid}" spec="OperatorSchedule"/>
    </run>
</beast>
'''
    out_path = os.path.join(output_dir, f"{fid}_25_taxon_EXECUTABLE.xml")
    with open(out_path, "w") as f:
        f.write(xml)
    print(f"[✓] Generated: {out_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input FASTA file")
    parser.add_argument("--output-dir", default=".", help="Output directory")
    args = parser.parse_args()
    
    records = list(SeqIO.parse(args.input, "fasta"))
    gene_name = os.path.basename(args.input).replace(".fasta", "")
    generate_xml(gene_name, records, args.output_dir)