# Release checklist: from this package to public posting

Pancreas Mission publication package, December 2026. Companion to MANUSCRIPT.md and REPRODUCIBILITY.md in this folder.

Nothing on this list has been executed. No file has been posted, submitted, uploaded, or sent anywhere by this task. Every step below waits for the decisions marked as Brody's.

## The single decision Brody has to make

**Which venue, or combination of venues, the work is posted to first.** Everything else on this list is preparation Muse can do, or a short confirmation only Brody can give. The venue options are assessed in Section 2 on the mission's own grounds: free, and no permission required from any institution, funder, or gatekeeper beyond the venue's own ordinary account and screening steps.

## 1. Steps, in order, with owners

### Before any posting

1. **Choose the venue (or combination).** Owner: Brody. This is the single decision above. Options and requirements are in Section 2.
2. **Approve the manuscript text as final.** Owner: Brody. The manuscript in this folder is the exact text that would be posted. His approval covers the title, the abstract, and the acknowledgements wording, including the family history sentence, which is his to approve because it is his family.
3. **Confirm the author line.** Owner: Brody. As drafted: Brody H, BAAL STUDIOS (Pancreas Mission). No other name appears anywhere in the package, and his real name, home town, and family details beyond the one approved grandfather sentence are not in it.
4. **Confirm the AI transparency wording.** Owner: Brody. The acknowledgements and transparency note in the manuscript discloses AI assistance plainly and states that no AI system is an author and that the human author takes full responsibility. That wording is already written; it needs his yes, not his drafting.
5. **Pick a licence for the release.** Owner: Brody, from options Muse lays out. The practical options are CC BY 4.0 (anyone may reuse with credit, the standard for open preprints and the licence most of the underlying public data already travels under) or CC BY NC 4.0 (reuse with credit, no commercial use). Muse recommendation, for his decision only: CC BY 4.0, because the mission's stated purpose is that the results belong to everyone, and a non commercial clause is the one term that would let a future gatekeeper argue about who may build on it.
6. **Freeze the release copy of the code and results.** Owner: Muse. Assemble a clean release folder from the study folders named in REPRODUCIBILITY.md: the manuscript, the reproducibility document, the benchmark and pipeline code with their tests, every wave's code and results tables, and the provenance documents. Exclude working scratch, virtual environments, and the bulk raw public matrices (each is listed by accession in REPRODUCIBILITY.md and redownloadable from its source). Verify the frozen copy by rerunning the benchmark and pipeline test suites from inside it (19 tests each at the time of writing) and by checking that every number in the manuscript's abstract appears in a results file inside the release folder.
7. **Generate the posting files.** Owner: Muse. A PDF of the manuscript for venues that take PDF, the Markdown source for venues and repositories that take text, and a one page plain language summary drawn only from the abstract, for the social post that will carry the link when Brody decides to make one. No summary wording goes anywhere until step 2 is done.

### Posting, per venue chosen in step 1

8. **Public repository release (if chosen).** Owner: Muse prepares, Brody's go ahead executes. Create the public repository under the BAAL STUDIOS presence, upload the frozen release folder, tag it as version 1.0, and turn on the repository's Zenodo integration (or deposit the same folder to Zenodo directly) so the release carries a DOI. Requirements: a free account, no fee, no permission, no screening. Time from go ahead to live: same day.
9. **Preprint server (if chosen).** Owner: Brody executes the submission itself, Muse prepares everything for it. Prepare the submission package: PDF, title page details, subject classification (quantitative biology / genomics or the server's nearest category), the abstract as plain text, and the licence selection from step 5. The submitting author account must be Brody's, in the author name from step 3, because preprint servers require the submitting account to belong to an author. Requirements per server are in Section 2. Muse cannot submit in his name and will not; his part is one account creation and one submission session, with every field pre filled from this package.
10. **Record the posting.** Owner: Muse. The moment any venue goes live, log the venue, the date, the exact URL, and the DOI if one is issued, as an activity entry on the mission goal and in a RELEASE-LOG.md in this folder, and upload a copy of the posted files to the Pancreas folder of the AI POWERED HUMAN HEALTH Drive folder so the posted version is archived beside the research. Nothing about the posted text may be silently edited afterward; any correction becomes a version 1.1 with its own log entry.

### After posting

11. **Announce, only on Brody's word.** Owner: Brody decides, Muse drafts. The mission's social channels can carry the plain language summary and the link. No announcement is drafted as part of this package, and none goes out on the strength of the posting alone.
12. **Watch for responses in the ordinary inbox sweeps.** Owner: Muse. Any reply, correction, or replication attempt that arrives through the mission's existing channels is reported to Brody as it lands. No outreach is made to anyone about the posting, per the mission's standing no outreach rule.

## 2. Venue options, assessed on free and no permission grounds

**Option A: public repository release with a Zenodo DOI (GitHub plus Zenodo, or Zenodo alone).**
Cost: free. Permission: none; an account only. Screening: none. DOI: yes, through Zenodo, free. Speed: same day. Strengths: complete control of the exact files, the code and results travel with the paper, the DOI makes it citable, and nothing about it can be rejected by a screener. Weaknesses: it is not indexed as a preprint by the scholarly indexes, and discovery depends on the announcement in step 11. Fit with the mission's founding strategy (finished work, published openly, that people meet as results): the strongest fit, because nothing stands between the work and the reader.

**Option B: bioRxiv.**
Cost: free. Permission: none from any institution; an author account and the server's own screening for scope and basic standards, which is a check, not a permission. Requirements: submitting author account, PDF, title page, subject category, licence choice at submission. Speed: typically a few days including screening. Strengths: indexed, discoverable by exactly the research community this work speaks to, standard preprint practice in this field, DOI issued. Weaknesses: screening can ask questions or decline, and the submitting account and submission act must be the author's own (step 9).

**Option C: medRxiv.**
Cost: free. Permission: none, but screening is stricter than bioRxiv and health related manuscripts receive additional checks, including ethics and reporting questions this programme can answer from its own documents (public data only, no human subjects recruited, no patient contact). Requirements: as bioRxiv, with more declarations. Speed: slower than bioRxiv. Strengths: the clinical audience for an early detection paper. Weaknesses: the highest chance of a screening delay or decline of any option here, and its norms assume institutional clinical research, which this programme deliberately is not.

**Option D: OSF Preprints.**
Cost: free. Permission: none; an account only. Screening: minimal moderation. DOI: yes. Speed: same day to a few days. Strengths: nearly as open as Option A with preprint indexing on top. Weaknesses: less field specific discovery than bioRxiv.

**Combinations that make sense.** A plus B is the natural pairing: the repository release carries the code, data provenance, and DOI on day one, and the bioRxiv posting carries the manuscript into the field's index a few days later, each linking to the other. A alone is fully sufficient if Brody wants no screening step of any kind. C is not recommended as the first venue; it can be added later if the clinical audience becomes the priority.

## 3. What is deliberately not on this list

No journal submission (fees, permission structures, and months of gatekeeping are the opposite of the mission's model, and no journal step is needed for the work to be public and citable). No press or media outreach, no emails to researchers, and no contact with any dataset custodian, consortium, or institution, per the standing no outreach rule. No posting of anything about Brody's own genetic or health data: the personal variant panel exists in the workspace, contains no results about him yet, and is not part of this package or of any release built from it.
