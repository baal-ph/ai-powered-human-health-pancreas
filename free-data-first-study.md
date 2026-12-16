# Free Data First Study: Genetic Liability to Type 2 Diabetes and Pancreatic Cancer

## What this study is

This is the first real analysis run for the Pancreas Mission on free open data, completed in this wave. It asks one narrow question in both directions: does genetic liability to type 2 diabetes change the risk of pancreatic cancer, and does genetic liability to pancreatic cancer change the risk of type 2 diabetes? The method is two sample Mendelian randomization, which uses genetic variants as natural instruments. Because the variants are fixed at conception, they are much less tangled up with lifestyle, treatment, and the diseases themselves than ordinary observational comparisons.

The headline answer is plain: in the well powered direction, no effect was found. In the reverse direction, the data were too thin to say anything firm. Both halves of that answer are reported exactly as computed.

## The datasets, exactly as used

Type 2 diabetes: the DIAMANTE consortium European ancestry meta analysis from Mahajan et al. (2022), downloaded from the DIAGRAM consortium site. The full study behind it covers 180,834 diabetes cases and 1,159,055 controls across ancestries, with the European ancestry share at 51.1 percent of the total effective sample size of 492,191. The file holds 10,454,875 variant rows on genome build GRCh37. The download checksum matches the checksum DIAGRAM publishes for this file.

Pancreatic cancer: FinnGen Release 11, endpoint C3_PANCREAS_EXALLC, malignant neoplasm of pancreas with controls excluding all cancers. That is 1,992 cases and 345,118 controls, with 21,304,579 variant rows on genome build GRCh38.

The two datasets come from different studies and different populations, a large international diabetes meta analysis on one side and the Finnish FinnGen biobank on the other. They were chosen on purpose so that exposure and outcome never come from the same underlying cohort. Because the genome builds differ, variants were matched between the files by rsID, never by chromosome position.

Full download addresses, file sizes, checksums, and line counts for both datasets are recorded in the study folder in PROVENANCE.md.

## How the analysis ran

Instruments were genetic variants associated with the exposure trait at genome wide significance, meaning a p value below 5 times 10 to the power of minus 8, with an effect allele frequency between 0.01 and 0.99. Instruments were then pruned so that no two kept variants sit within 250,000 base pairs of each other on the same chromosome, keeping the most significant variant in each window. This distance based pruning is an approximation to true linkage disequilibrium clumping, which needs a reference panel this wave did not use, and it is labelled as an approximation here and in the code.

Exposure and outcome alleles were harmonised variant by variant. Where the outcome file listed the alleles in the opposite order, the outcome effect was flipped to match. Palindromic variants, where the two alleles are mirror pairs such as A with T, were dropped when their allele frequency was close to one half in either dataset, because their strand cannot be resolved safely.

The primary estimate is the inverse variance weighted method. Two sensitivity methods were run alongside it: MR Egger, which also tests for a certain kind of bias called directional pleiotropy through its intercept, and the weighted median, which stays valid even if up to half of the instrument weight comes from invalid variants. Heterogeneity across instruments was measured with the Cochran Q test. Effect sizes are odds ratios per one unit increase in the log odds of genetic liability to the exposure trait.

## Results: diabetes liability and pancreatic cancer risk

Of 17,429 genome wide significant diabetes variants, pruning kept 265. Of those, 258 were found in the pancreatic cancer file, 8 were dropped as ambiguous palindromic variants, and 250 instruments went into the final analysis. Their average instrument strength was strong, with a mean F statistic of about 70, well above the usual weak instrument worry line of 10.

* Inverse variance weighted, the primary method: odds ratio 1.03, with a 95 percent confidence interval from 0.95 to 1.12, p value 0.50.
* MR Egger: odds ratio 1.03, confidence interval 0.94 to 1.13, p value 0.55. The Egger intercept was 0.001 with a p value of 0.74, which gives no sign of directional pleiotropy.
* Weighted median: odds ratio 1.15, confidence interval 1.00 to 1.32, p value 0.053.
* Heterogeneity: Cochran Q was 321 on 249 degrees of freedom, p value 0.0013, so the instruments do not all tell exactly the same story. The reported interval already uses a random effects style standard error that widens for this.

In plain language: genetic liability to type 2 diabetes showed no detectable effect on pancreatic cancer risk in this analysis. The primary method and MR Egger agree closely on an estimate very near no effect, and the interval rules out large effects in either direction, though it cannot rule out a small effect of roughly ten percent or less. The weighted median sits a little higher and just misses the usual significance line; because it disagrees with the other two methods, it is reported here as an inconsistency to note, not as a finding.

## Results: pancreatic cancer liability and diabetes risk

This direction is weak, and the numbers must be read with that warning in front of them. FinnGen recorded 110 genome wide significant pancreatic cancer rows. After keeping single letter variants only and pruning, just 3 independent instruments remained, from the TERT region on chromosome 5, the ABO region on chromosome 9, and the BCAR1 and CTRB region on chromosome 16. The chromosome 9 lead variant was not present in the diabetes file at all, which left 2 instruments in the final analysis.

* Inverse variance weighted: odds ratio 1.02, confidence interval 0.98 to 1.07, p value 0.37, based on 2 instruments only.
* Weighted median: odds ratio 1.02, confidence interval 0.97 to 1.08, p value 0.39.
* MR Egger could not be run, because it needs at least 3 instruments.
* Heterogeneity: Cochran Q was 0.02 on 1 degree of freedom, p value 0.89, which means almost nothing with only 2 instruments.

In plain language: this direction found no signal, but with 2 instruments and fewer than 2,000 pancreatic cancer cases behind them, it had very little power to find one. The honest reading is that the reverse direction is unanswered by this dataset, not answered in the negative.

## Genetic correlation

Genetic correlation by LD score regression was not run in this wave: the two files sit on different genome builds and no validated pair of munged HapMap3 files for both traits could be produced from free inputs this wave, so the number is absent rather than forced.

## What this result does and does not mean

It does mean that, in European ancestry genetic data, carrying a heavier inherited liability to type 2 diabetes does not appear to raise pancreatic cancer risk by any large amount. That is a real, if quiet, piece of knowledge: it points away from diabetes liability itself as a strong direct driver of pancreatic cancer, and toward the other explanations for why the two diseases travel together in clinics, such as shared risk factors, shared environment, and the cancer causing diabetes rather than the other way round.

It does not test the new onset diabetes early detection question at all. Mendelian randomization studies lifelong genetic liability. It says nothing about a person whose blood sugar suddenly changes in their fifties, which is the clinical warning sign the Pancreas Mission cares most about. A null result here does not weaken the early detection idea, because that idea rests on the cancer changing the body, not on inherited diabetes risk causing the cancer.

It also does not prove there is no effect at all. A small effect inside the reported interval remains possible, the weighted median result leaves a question mark over modest positive effects, and these are European ancestry data, so the answer may differ in other populations.

## Limitations, stated plainly

* Pruning used distance between variants, not measured linkage disequilibrium, so some kept instruments may still be partly correlated, and some truly independent signals may have been merged away.
* The reverse direction rests on 2 instruments from a pancreatic cancer sample of 1,992 cases. It is exploratory only and should not be quoted as evidence of no effect.
* Heterogeneity in the forward direction was real (Q test p value 0.0013). The methods disagree slightly, with the weighted median higher than the other two, and this analysis cannot say why.
* Both datasets are European ancestry. Nothing here should be carried over to other ancestries without new data.
* The diabetes file does not publish its own European case and control counts, so the sample description relies on the consortium document, which gives the European share of effective sample size rather than an exact split.
* Small overlap between the FinnGen cohort and individual European cohorts inside the large diabetes meta analysis cannot be fully excluded. With a null forward result, any such overlap would be expected to bias toward finding an association, not toward hiding one, so it does not explain the null away.
* Genome builds differ between the files. Matching by rsID avoids position errors, but a small number of variants may have been lost or mismatched where rsIDs have been merged or retired.

## Reproducing this run

Everything needed sits in the Pancreas Mission goal folder under hidden_files/free_data_study: the two downloaded datasets in data, the single analysis script in scripts (run_mr.py), the run log and machine readable results plus both harmonised instrument tables in results, and PROVENANCE.md with every source address and checksum. Running the script again on the downloaded files regenerates the numbers quoted here.
