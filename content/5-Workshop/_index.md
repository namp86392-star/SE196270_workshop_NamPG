+++
title = "Workshop"
weight = 5
pre = "<b>5. </b>"
+++

# AWS Cloud Security: Hands-on Workshop Notes

This page brings together the practical AWS topics recorded in my [Worklog]({{% relref "1-Worklog" %}}). It is a study and lab summary for the Workshop section; the source entries do not state a separate workshop date, organizer, audience, or presentation result.

## Learning objectives

- Understand how AWS controls identities, network access, compute resources, data, and encryption keys.
- Practice the lab tasks recorded in the weekly worklog and explain the security purpose of each service.
- Relate monitoring and web traffic controls to the security of a cloud application.

## Practical learning path

| Worklog | Topic and recorded activity |
| --- | --- |
| [Week 2]({{% relref "1-Worklog/1.2-Week2" %}}) | IAM users, roles, policies, and access management |
| [Week 3]({{% relref "1-Worklog/1.3-Week3" %}}) | VPC structure and network security |
| [Week 4]({{% relref "1-Worklog/1.4-Week4" %}}) | Amazon EC2 and server security |
| [Week 6]({{% relref "1-Worklog/1.6-Week6" %}}) | Amazon S3 and data security |
| [Week 7]({{% relref "1-Worklog/1.7-Week7" %}}) | CloudWatch metrics, logs, and alarms |
| [Week 8]({{% relref "1-Worklog/1.8-Week8" %}}) | AWS CLI and resource management |
| [Week 9]({{% relref "1-Worklog/1.9-Week9" %}}) | IAM permissions boundaries and effective permissions |
| [Week 10]({{% relref "1-Worklog/1.10-Week10" %}}) | AWS WAF, Web ACLs, and rule behavior |
| [Week 11]({{% relref "1-Worklog/1.11-Week11" %}}) | AWS KMS and encryption key management |

## Example exercise: IAM permissions boundaries

The [Week 9 worklog]({{% relref "1-Worklog/1.9-Week9" %}}) records a focused exercise on limiting the maximum permissions of an IAM user or role. The sequence was to study identity-based policies and permissions boundaries, configure a boundary following the [First Cloud Journey lab](https://000030.awsfcaj.com/), observe how access changes, and compare the resulting permissions with those granted by the identity policy. The recorded outcome was a clearer understanding that effective access must satisfy both the granting policy and the boundary. This illustrates the principle of least privilege.

## Related learning events

The [AWS Cloud and AI Day Hanoi watch party in Ho Chi Minh City]({{% relref "4-EventParticipated/even1" %}}) and [Cloud Mastery]({{% relref "4-EventParticipated/even3" %}}) are documented separately under Events. Their pages provide the event details and available photos. They are included here as related learning activities, not as evidence that the lab series was presented at either event.

## Materials and result

The weekly worklog pages above are the primary record of activities and outcomes; each links to its relevant First Cloud Journey lab material. The available records do not include a standalone workshop slide deck, attendance list, or demonstration video.
