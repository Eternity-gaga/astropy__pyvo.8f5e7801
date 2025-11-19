"""
Class used to resolve each static REFERENCE found in mivot_block.
"""
from copy import deepcopy
from pyvo.mivot.utils.exceptions import MivotError
from pyvo.mivot.utils.xpath_utils import XPath
from pyvo.utils.prototype import prototype_feature


@prototype_feature('MIVOT')
class StaticReferenceResolver:
    """
    Namespace for the function processing the static REFERENCEs
    """
    @staticmethod
    def resolve(annotation_seeker, templates_ref, mivot_block):
        """
        Resolve all static REFERENCEs found in the mivot_block.
        The referenced objects are first searched in GLOBALS and then in the templates_ref table.
        REFERENCE elements are replaced with the referenced objects set with the roles of the REFERENCEs.
        Works even if REFERENCE tags are numbered by the former processing.
        Parameters
        ----------
        annotation_seeker : AnnotationSeeker
            Utility to extract desired elements from the mapping block.
        templates_ref : str
            Identifier of the table where the mivot_block comes from.
        mivot_block : xml.etree.ElementTree
            The XML element object.
        Returns
        -------
        int
            The number of references resolved.
        Raises
        ------
        MappingError
            If the reference cannot be resolved.
        NotImplementedError
            If the reference is dynamic.
        """
        resolved_refs = 0
        return resolved_refs
