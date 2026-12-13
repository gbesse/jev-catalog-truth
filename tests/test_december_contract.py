import unittest
from app import adapt
from review_core import InputError


class Contract(unittest.TestCase):
    def test_namespace_is_part_of_component_identity(self):
        def entity(namespace, owner):
            return f"""apiVersion: backstage.io/v1alpha1
kind: Component
metadata:
  name: service
{namespace}spec:
  type: service
  owner: {owner}
  lifecycle: production
"""

        context = {"readme_excerpt": "text", "reason": "owner change"}
        with self.assertRaisesRegex(InputError, "entity_mismatch"):
            adapt(
                dict(
                    context,
                    before_yaml=entity("  namespace: internal\n", "a"),
                    after_yaml=entity("", "b"),
                )
            )
        self.assertEqual(
            adapt(
                dict(
                    context,
                    before_yaml=entity("  namespace: default\n", "a"),
                    after_yaml=entity("", "b"),
                )
            )["subject"],
            "service",
        )
