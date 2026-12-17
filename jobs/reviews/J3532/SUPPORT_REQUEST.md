# Support request for Ben to send (NOT SENT)

Ben sends this through his own GitHub support account. No agent sends it as him. Attach the private evidence through the support channel only, never in a public issue or comment.

Subject: Remove cached personal information from rewritten repository history

I own TheLaughingGod1986/history-of-science. Personal account addresses were accidentally recorded in repository files and commit identities. The affected branches and tags were rewritten on 10 December 2026; the main push finished at 08:27 UTC. The repository stays public.

Please advise on removing cached views and old commits that are still reachable by commit id or through retained pull-request references, including closed pull requests. Pull request #180 is a protected discussion and must stay open. The pre-rewrite mirror held 1,058 pull-request refs; those were not force-pushed or deleted. Please tell me which references and caches you can purge without closing that discussion.

Supporting evidence (the private inventory can be supplied through this channel):
- 3,722 commits rewritten, none dropped. Old-to-new commit map SHA-256 3a543248816b45d103ca3f78529e90d1172379b53635e6d67395dee60c187c00.
- Rewritten main 170afffd41d6f6ee5f6c5afb76fb822051d11850; main tree 4272c151a19c806f4a90d6e7a9d5bbbcbda23e06 unchanged.
- One follow-up commit carried the old identity and was rebuilt at 09:00 UTC the same day.
- Final fresh-clone scans: 09:02 UTC 10 Dec (871 heads/tags) and 07:47 UTC 11 Dec (872 heads/tags, 3,495 commits). Both found zero personal-address matches, and no branch or tag reaches a rewritten old commit.
- All of our working copies were re-cloned from the rewritten history. The original history is kept privately in a verified backup and will not be uploaded publicly.

Addendum (13 December 2026): three later commits carried a personal address in their author or committer identity: e6eb281188315056d2652a3024e61239afb50233 (merge of pull request #1026), 79b79383 (pull request #1028) and 47e7a3ee (merge of pull request #1028). The affected branches were rewritten on 13 December 2026 at 08:08 UTC (32 refs, 54 commits, trees unchanged; new main 369703272098acea57265c2f6bde4d57a8962c74). Pull requests #1026, #1027 and #1028 still hold the old commits through their retained references. Please purge those old commits and cached views too.

Until you confirm the cleanup and we verify it, old pull-request references and cached views are treated as potentially accessible. I understand this cannot remove copies already downloaded elsewhere.
