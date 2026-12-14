# Metadata contract

Supply platform, title and description. Optional tags are an array. For youtube-video the local profile checks 100 title characters, 5,000 description characters, angle brackets and a 500-character tag budget counting separators and quotes around spaced tags. It flags duplicates and likely dropped tags. Recheck [YouTube video snippet documentation](https://developers.google.com/youtube/v3/docs/videos) for changes. Code point counts, separator handling and backend filtering may differ from platform behavior. The tool cannot guarantee platform acceptance.

For another platform supply profile with integer title, description and tags character limits under the same counting convention. This is a draft budget only. Byte limits, display truncation or custom conventions need platform-specific checks. Optional opportunities require query, basis and scores of 0–5 for relevance, gap and effort. The ordering uses relevance × gap divided by one plus effort. A score is never a volume estimate.

The example has a duplicate mint tag. Remove the duplicate before handoff. Its opportunity score of five comes from a hypothetical editorial assessment.
