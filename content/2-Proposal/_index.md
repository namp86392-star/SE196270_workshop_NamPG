+++
title = "Proposal"
weight = 2
pre = "<b>2. </b>"
+++

# Securing Data in Amazon S3

**Workshop proposal: IAM and access control in practice**

- **Proposed by:** Phạm Giang Nam (SE196270)
- **Major:** Information Assurance
- **Context:** Workforce Bootcamp - First Cloud AI Journey, Amazon Web Services Viet Nam Company Limited
- **Internship period:** 14 September – 14 December 2026

This is a **proposed plan**, not a report of a workshop that has already taken place. It draws on topics documented in the [worklog]({{< relref "1-Worklog" >}}), especially IAM, Amazon S3, and AWS CLI. The event date, participants, and actual results will be added when confirmed.

## 1. Executive Summary

The proposed workshop teaches participants to protect an Amazon S3 bucket used for test data. Participants will verify **Block Public Access**, use default **SSE-S3 encryption**, design an IAM policy following **least privilege**, and test both allowed and denied operations. The lab uses nonsensitive sample data in a learning account and is planned for **90 minutes**.

The goal is for participants to explain why a private bucket still requires explicit access control and to verify their own configuration. The workshop does not require deploying a web application or production system.

## 2. Problem Statement and Proposed Solution

### The problem

Overly broad S3 access settings, or a failure to test permissions after configuration, can expose stored files unintentionally. New learners can also confuse an identity's IAM permissions with a bucket's public access settings.

### Proposed solution

A short lab will use **one private bucket**, **a small set of sample files**, and **a test identity with limited permissions**. Participants will keep Block Public Access enabled, verify default encryption, and grant only the actions needed on the selected bucket or prefix. They will then test an allowed request, test a denied request, and compare the results with the IAM policy.

### Learning value

- Connect the documented topics from [week 2: IAM]({{< relref "1-Worklog/1.2-Week2" >}}), [week 6: S3]({{< relref "1-Worklog/1.6-Week6" >}}), and [week 8: AWS CLI]({{< relref "1-Worklog/1.8-Week8" >}}) in one practical scenario.
- Use a clear test: an authorized identity can read the sample file while an identity without the required permission is denied.
- Repeat the exercise with sample data without making the bucket public.

## 3. Solution Architecture

{{< mermaid >}}
graph LR
    A["Participant<br/>AWS Console or AWS CLI"] --> B["Test identity<br/>limited IAM policy"]
    B --> C["Amazon S3<br/>private bucket and sample files"]
    D["S3 Block Public Access"] --> C
    E["Default SSE-S3 encryption"] --> C
{{< /mermaid >}}

| Component | Role in the lab |
| --- | --- |
| AWS Identity and Access Management (IAM) | Limits the test identity to the actions and resources needed. |
| Amazon S3 | Stores sample files in a bucket without public access. |
| S3 Block Public Access | Prevents settings that would grant public access to the bucket or objects. |
| SSE-S3 | Encrypts stored objects with keys managed by Amazon S3. |
| AWS Console / AWS CLI | Configures the lab and verifies access results. |

The lab is limited to these components. VPC, EC2, and AWS KMS are not required for its learning objective.

## 4. Technical Implementation and Workshop Agenda

**Preparation:** Obtain permission to use a learning AWS account, choose a Region and unique bucket name, prepare sample files without personal information, and confirm the permissions needed to create the bucket and manage the test IAM identity. The instructor prepares a least-privilege policy example; participants work only within their permitted account scope.

| Segment | Planned time | Activity |
| --- | ---: | --- |
| Introduction | 10 minutes | Risks of broad permissions and the goal of protecting S3 data. |
| Bucket configuration | 20 minutes | Create a test bucket; verify Block Public Access and default SSE-S3 encryption. |
| IAM permissions | 25 minutes | Scope bucket listing, object upload, or object read permissions to the lab scenario. |
| Verification | 25 minutes | Test an authorized action and an out-of-scope action; record the results. |
| Review and cleanup | 10 minutes | Summarize lessons and remove test files and resources under the lab account's procedure. |

**Planned evidence:** the architecture above, screenshots of bucket settings, the IAM policy used, and a table of allowed and denied tests. Screenshots should hide account IDs and information that does not need to be published.

## 5. Timeline and Milestones

1. **Before the workshop:** finish the guide, sample IAM policy, test data, and account permission check.
2. **During the workshop:** follow the 90-minute agenda and record questions.
3. **After the workshop:** compare test results with the objectives, clean up resources, and document actual results in the [Workshop]({{< relref "5-Workshop" >}}) section.

The exact event date and attendance are unconfirmed, so they are not presented as completed facts.

## 6. Budget Estimation

The plan uses a small set of sample files, a short lab session, and resource cleanup afterward. Possible charges include **S3 storage, S3 requests, and data transfer**, depending on the Region, account type, and actual usage. The IAM policy and SSE-S3 choice in this lab do not require a separate AWS KMS key.

There are no confirmed usage inputs for a credible total price. Before running the workshop, enter the Region, data volume, request count, and storage duration in the [AWS Pricing Calculator](https://calculator.aws/) and check the lab account's spending limit. **Do not assume the lab is free.**

## 7. Risk Assessment

| Risk | Impact | Mitigation |
| --- | --- | --- |
| IAM policy grants excessive permissions | High | Scope actions and ARNs to the lab; test an out-of-scope action. |
| Bucket or objects become public unintentionally | High | Keep Block Public Access enabled; avoid public bucket policies; verify settings before uploading. |
| Learning account lacks required permissions | Medium | Check permissions beforehand; prepare screenshots and a guided alternative if live actions are unavailable. |
| Resources are left running or stored after the lab | Medium | Limit sample data, estimate costs in advance, and remove test resources afterward. |

## 8. Expected Outcomes

Participants are expected to be able to create and inspect a private S3 bucket, explain the roles of Block Public Access and SSE-S3, read or write a scoped IAM policy, and use access-test results to show that permissions behave as intended. The planned deliverables are a lab guide, architecture diagram, sample policy, and a test record with sensitive information removed.

**AWS references:** [Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) · [S3 security best practices](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html) · [AWS Pricing Calculator](https://calculator.aws/)
